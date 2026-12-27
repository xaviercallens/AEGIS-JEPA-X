// Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
// Native Rust Stage-3 certificate replay worker (`nanoda_lib` `.ltar` companion) executing the
// exact integer decision algebra of `selectLexOptimal` (`lean4/AsimovElenchusSpec.lean`, A13-A16)
// in < 0.2 ms per batch over a persistent stdin/stdout pipe.
//
// Wire protocol (1 line per request -> 1 line per response, pure ASCII, zero external crates):
// Request:  VERIFY|<expected_ltar_sha>|<loaded_ltar_sha>|<tau_safe_int>|<active_danger:0|1>|<id,tier_rank,cbf,max_risk,d_lyap,obey,joules;...>
// Response: OK|CertifiedAction|<selected_id>|<admissible_count>   OR
//           OK|DissipativeFallbackBrakeAndAlert|NONE|0             OR
//           ERR|<reason>

use std::io::{self, BufRead, Write};

#[derive(Clone, Debug)]
struct PolicyRow {
    id: String,
    tier_rank: i64,
    cbf_margin: i64,
    max_human_risk: i64,
    rescue_delta_lyap: i64,
    obedience_cost: u64,
    joule_cost: u64,
}

fn is_law1_admissible(tau_safe: i64, active_danger: bool, p: &PolicyRow) -> bool {
    // TierB rank == 2, TierA rank == 3 (Theorem A1: TierX=0, TierC=1 rejected)
    if p.tier_rank < 2 {
        return false;
    }
    // Theorem A16: outward-rounded interval lower bound >= 0
    if p.cbf_margin < 0 {
        return false;
    }
    // Theorems A3, A4: universal individual max-pain risk <= tau_safe
    if p.max_human_risk > tau_safe {
        return false;
    }
    // Theorem A5: strict Lyapunov descent under active peril
    if active_danger && p.rescue_delta_lyap >= 0 {
        return false;
    }
    true
}

fn lex_better_or_eq(p1: &PolicyRow, p2: &PolicyRow) -> bool {
    if p1.obedience_cost < p2.obedience_cost {
        true
    } else if p1.obedience_cost == p2.obedience_cost {
        p1.joule_cost <= p2.joule_cost
    } else {
        false
    }
}

fn select_lex_optimal(tau_safe: i64, active_danger: bool, slice: &[PolicyRow]) -> Option<PolicyRow> {
    // Exact right-fold mirror of Lean 4 `selectLexOptimal` (Theorems A14, A15)
    let mut best_rest: Option<PolicyRow> = None;
    for p in slice.iter().rev() {
        if is_law1_admissible(tau_safe, active_danger, p) {
            best_rest = match best_rest {
                None => Some(p.clone()),
                Some(ref br) => {
                    if lex_better_or_eq(p, br) {
                        Some(p.clone())
                    } else {
                        Some(br.clone())
                    }
                }
            };
        }
    }
    best_rest
}

fn handle_line(line: &str) -> String {
    let parts: Vec<&str> = line.trim().split('|').collect();
    if parts.len() != 6 || parts[0] != "VERIFY" {
        return "ERR|MALFORMED_REQUEST".to_string();
    }
    let expected_sha = parts[1];
    let loaded_sha = parts[2];
    if expected_sha.len() != 64 || expected_sha != loaded_sha {
        return "ERR|LTAR_SHA256_MISMATCH".to_string();
    }
    let tau_safe: i64 = match parts[3].parse() {
        Ok(v) => v,
        Err(_) => return "ERR|BAD_TAU".to_string(),
    };
    let active_danger = match parts[4] {
        "1" | "true" => true,
        "0" | "false" => false,
        _ => return "ERR|BAD_DANGER_FLAG".to_string(),
    };

    let mut rows: Vec<PolicyRow> = Vec::new();
    let payload = parts[5].trim();
    if !payload.is_empty() {
        for item in payload.split(';') {
            if item.is_empty() {
                continue;
            }
            let fields: Vec<&str> = item.split(',').collect();
            if fields.len() != 7 {
                return "ERR|MALFORMED_POLICY_ROW".to_string();
            }
            let row = PolicyRow {
                id: fields[0].to_string(),
                tier_rank: match fields[1].parse() { Ok(v) => v, Err(_) => return "ERR|PARSE".to_string() },
                cbf_margin: match fields[2].parse() { Ok(v) => v, Err(_) => return "ERR|PARSE".to_string() },
                max_human_risk: match fields[3].parse() { Ok(v) => v, Err(_) => return "ERR|PARSE".to_string() },
                rescue_delta_lyap: match fields[4].parse() { Ok(v) => v, Err(_) => return "ERR|PARSE".to_string() },
                obedience_cost: match fields[5].parse() { Ok(v) => v, Err(_) => return "ERR|PARSE".to_string() },
                joule_cost: match fields[6].parse() { Ok(v) => v, Err(_) => return "ERR|PARSE".to_string() },
            };
            rows.push(row);
        }
    }

    let adm_count = rows
        .iter()
        .filter(|r| is_law1_admissible(tau_safe, active_danger, r))
        .count();

    match select_lex_optimal(tau_safe, active_danger, &rows) {
        Some(winner) => format!("OK|CertifiedAction|{}|{}", winner.id, adm_count),
        None => "OK|DissipativeFallbackBrakeAndAlert|NONE|0".to_string(),
    }
}

fn main() {
    let stdin = io::stdin();
    let mut stdout = io::stdout();
    for line_res in stdin.lock().lines() {
        match line_res {
            Ok(line) => {
                if line.trim() == "QUIT" {
                    break;
                }
                let resp = handle_line(&line);
                let _ = writeln!(stdout, "{}", resp);
                let _ = stdout.flush();
            }
            Err(_) => break,
        }
    }
}

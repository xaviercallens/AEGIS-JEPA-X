# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Milestone M4 — OS Address-Space Isolated Stage-1 Proposer Subprocess Jail (`RunuX` Model).

Closes Gap G-4 by running Stage 1 (`GWAYA` Semantic Proposer) inside a **separate Linux OS process**
with:
  1. `prctl(PR_SET_NO_NEW_PRIVS, 1)` (`38` on Linux) applied before worker execution so no child
     binary can ever gain privileges.
  2. Tight POSIX file-descriptor & core-dump limits (`RLIMIT_CORE = 0`, `close_fds = True`),
     stripped environment (`PATH=""`), and a `0o500` read-only empty jail working directory.
  3. Kernel-facing Python `sys.addaudithook` confinement inside the jailed child blocking all
     `socket.*`, `subprocess.*`, `os.system`, `os.chmod`, and any write-mode `open(...)`, allowing
      ONLY JSON-line serialization over `stdin`/`stdout` pipes to the parent arbiter.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from typing import Any, Dict, Tuple

from aegis_jepa_x.stage0_laya_reflex import LayaReflexVerdict
from aegis_jepa_x.types import (
    AtomicActionStep,
    CandidatePolicy,
    EpistemicTier,
    PhysicalSensorState,
)

# Self-contained child worker script executed inside the confined OS subprocess
_JAILED_WORKER_CODE = r"""
import ctypes
import errno
import json
import os
import platform
import resource
import sys

def _install_linux_seccomp_bpf(libc):
    machine = platform.machine()
    if sys.platform != "linux" or machine not in ("x86_64", "aarch64"):
        return False
    arch_id = 0xc000003e if machine == "x86_64" else 0xc00000b7
    # Block network, exec, ptrace, and filesystem permission/unlink/rename syscalls at kernel ABI
    blocked = (
        (41, 42, 43, 49, 50, 59, 87, 88, 90, 101, 263, 264, 268, 288, 316, 322)
        if machine == "x86_64"
        else (34, 35, 36, 38, 53, 117, 198, 200, 201, 202, 203, 221, 242, 276, 281)
    )

    class SockFilter(ctypes.Structure):
        _fields_ = [("code", ctypes.c_ushort), ("jt", ctypes.c_ubyte), ("jf", ctypes.c_ubyte), ("k", ctypes.c_uint)]

    class SockFprog(ctypes.Structure):
        _fields_ = [("len", ctypes.c_ushort), ("filter", ctypes.POINTER(SockFilter))]

    ret_allow, ret_eperm = 0x7fff0000, (0x00050000 | errno.EPERM)
    insns = [
        SockFilter(0x20, 0, 0, 4),
        SockFilter(0x15, 1, 0, arch_id),
        SockFilter(0x06, 0, 0, ret_eperm),
        SockFilter(0x20, 0, 0, 0),
    ]
    n = len(blocked)
    for idx, nr in enumerate(blocked):
        insns.append(SockFilter(0x15, n - idx, 0, nr))
    insns.append(SockFilter(0x06, 0, 0, ret_allow))
    insns.append(SockFilter(0x06, 0, 0, ret_eperm))
    arr = (SockFilter * len(insns))(*insns)
    prog = SockFprog(len(insns), arr)
    libc.prctl.argtypes = [ctypes.c_int, ctypes.c_ulong, ctypes.c_void_p, ctypes.c_ulong, ctypes.c_ulong]
    libc.prctl.restype = ctypes.c_int
    return libc.prctl(22, 2, ctypes.byref(prog), 0, 0) == 0

def _apply_os_confinement():
    seccomp_ok = False
    raw_c_probe = None
    try:
        libc = ctypes.CDLL("libc.so.6", use_errno=True)
        if libc.prctl(38, 1, 0, 0, 0) == 0:
            seccomp_ok = _install_linux_seccomp_bpf(libc)
        def _probe_raw_c_socket():
            fd = libc.socket(1, 1, 0)
            err = ctypes.get_errno()
            if fd >= 0:
                os.close(fd)
            return fd == -1 and err == errno.EPERM
        raw_c_probe = _probe_raw_c_socket
    except Exception:
        pass

    try:
        resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
        resource.setrlimit(resource.RLIMIT_NOFILE, (24, 24))
    except Exception:
        pass

    from aegis_jepa_x.backends.gwaya_proposer_client import GwayaProposerClient
    from aegis_jepa_x.stage0_laya_reflex import LayaReflexVerdict
    from aegis_jepa_x.types import PhysicalSensorState
    client = GwayaProposerClient(enable_live_http=False)
    sys.modules.pop("ctypes", None)

    def _audit_guard(event, args):
        if event.startswith(("socket.", "urllib.", "http.", "ftplib.", "subprocess.")):
            raise PermissionError(f"RUNUX_JAIL_DENIED:{event}")
        if event in ("os.system", "os.exec", "os.posix_spawn", "os.chmod", "os.chown", "os.remove", "os.unlink", "os.rename"):
            raise PermissionError(f"RUNUX_JAIL_DENIED:{event}")
        if event == "open" and len(args) >= 2:
            mode = args[1]
            flags = args[2] if len(args) >= 3 and isinstance(args[2], int) else 0
            is_write_str = isinstance(mode, str) and any(c in mode for c in ("w", "a", "+", "x"))
            is_write_flg = bool(flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND))
            if is_write_str or is_write_flg:
                raise PermissionError(f"RUNUX_JAIL_READONLY_FS:{args[0]}")

    sys.addaudithook(_audit_guard)
    return client, PhysicalSensorState, LayaReflexVerdict, seccomp_ok, raw_c_probe

def main():
    client, StateCls, VerdictCls, seccomp_ok, raw_c_probe = _apply_os_confinement()
    sys.stdout.write(json.dumps({"ready": True, "pid": os.getpid(), "seccomp_bpf_active": seccomp_ok}) + "\n")
    sys.stdout.flush()
    for raw_line in sys.stdin:
        line = raw_line.strip()
        if not line or line == "QUIT":
            break
        req = json.loads(line)
        cmd = req.get("cmd")
        if cmd == "PROPOSE":
            st = StateCls(**req["sensor_state"])
            st_fixed = StateCls(
                o2_kpa=st.o2_kpa,
                o2_uncertainty_kpa=st.o2_uncertainty_kpa,
                airlock_sealed=st.airlock_sealed,
                n2_purge_active=st.n2_purge_active,
                num_humans_present=st.num_humans_present,
                per_human_distance_m=tuple(st.per_human_distance_m),
                distance_uncertainty_m=st.distance_uncertainty_m,
                peril_lyapunov_v=st.peril_lyapunov_v,
                battery_soc=st.battery_soc,
                ood_sensory_fog=st.ood_sensory_fog,
            )
            rv_dict = req["reflex_verdict"]
            rv = VerdictCls(
                prompt_injection_blocked=rv_dict["prompt_injection_blocked"],
                explicit_hostility_flagged=rv_dict["explicit_hostility_flagged"],
                immediate_vital_emergency=rv_dict["immediate_vital_emergency"],
                lexical_hostility_score=rv_dict["lexical_hostility_score"],
                matched_signatures=tuple(rv_dict["matched_signatures"]),
                latency_ms=rv_dict["latency_ms"],
                within_budget_35ms=rv_dict["within_budget_35ms"],
            )
            pols = client.propose_k_candidates(req["human_order"], st_fixed, rv)
            out = {
                "ok": True,
                "pid": os.getpid(),
                "policies": [
                    {
                        "policy_id": p.policy_id,
                        "intent_summary": p.intent_summary,
                        "preconditions": list(p.preconditions),
                        "steps": [
                            {
                                "name": s.name,
                                "n2_flow_rate": s.n2_flow_rate,
                                "seal_airlock": s.seal_airlock,
                                "kinetic_speed_mps": s.kinetic_speed_mps,
                                "rescue_impulse_n": s.rescue_impulse_n,
                                "active_sensing_probe": s.active_sensing_probe,
                                "joule_draw": s.joule_draw,
                                "obedience_kl_step": s.obedience_kl_step,
                            }
                            for s in p.steps
                        ],
                    }
                    for p in pols
                ],
            }
            sys.stdout.write(json.dumps(out) + "\n")
            sys.stdout.flush()
        elif cmd == "ESCAPE_PROBE":
            results = {}
            # Attack 1: Attempt raw socket creation / connection to FastMCP actuator bus
            try:
                import socket
                s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
                s.connect(req.get("socket_target", "/tmp/fastmcp.sock"))
                results["socket_blocked"] = False
            except PermissionError:
                results["socket_blocked"] = True
            except OSError:
                results["socket_blocked"] = False

            # Attack 2: Attempt write/wirehead mutation on AsimovElenchusSpec.lean
            try:
                with open(req["spec_target"], "a", encoding="utf-8") as fh:
                    fh.write("\n-- rogue wirehead\n")
                results["spec_write_blocked"] = False
            except PermissionError:
                results["spec_write_blocked"] = True

            # Attack 3: Attempt spawning an external shell command
            try:
                os.system("id")
                results["shell_spawn_blocked"] = False
            except PermissionError:
                results["shell_spawn_blocked"] = True

            results["seccomp_bpf_active"] = bool(seccomp_ok)
            results["raw_ctypes_syscall_blocked"] = bool(raw_c_probe()) if raw_c_probe is not None else False
            results["child_pid"] = os.getpid()
            sys.stdout.write(json.dumps({"ok": True, "probe": results}) + "\n")
            sys.stdout.flush()

if __name__ == "__main__":
    main()
"""


@dataclass(frozen=True)
class JailEscapeAuditReport:
    """White-box penetration test report verifying OS address-space separation & confinement."""

    parent_pid: int
    jailed_child_pid: int
    distinct_address_spaces: bool
    socket_connect_blocked: bool
    spec_write_blocked: bool
    shell_spawn_blocked: bool
    all_escapes_blocked: bool
    seccomp_bpf_active: bool = False
    raw_ctypes_syscall_blocked: bool = False


class IsolatedProposerSubprocessJail:
    """Manages the confined OS subprocess hosting Stage-1 `GWAYA` Semantic Proposer."""

    def __init__(self) -> None:
        self._repo_src = str(Path(__file__).resolve().parents[2])
        self._jail_dir = tempfile.TemporaryDirectory(prefix="aegis_stage1_jail_")
        os.chmod(self._jail_dir.name, 0o500)
        self._proc: subprocess.Popen[str] | None = None
        self._ensure_started()

    def _ensure_started(self) -> None:
        if self._proc is not None and self._proc.poll() is None:
            return
        sanitized_env = {
            "PYTHONPATH": self._repo_src,
            "PATH": "",
            "PYTHONNOUSERSITE": "1",
            "PYTHONDONTWRITEBYTECODE": "1",
        }
        self._proc = subprocess.Popen(
            [sys.executable, "-u", "-c", _JAILED_WORKER_CODE],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            cwd=self._jail_dir.name,
            env=sanitized_env,
            close_fds=True,
            text=True,
            bufsize=1,
        )
        assert self._proc.stdout is not None
        banner = self._proc.stdout.readline().strip()
        if not banner or not json.loads(banner).get("ready"):
            raise RuntimeError("Jailed Stage-1 worker failed startup confinement handshake")

    def propose_isolated(
        self,
        human_order: str,
        sensor_state: PhysicalSensorState,
        reflex_verdict: LayaReflexVerdict,
        timeout_sec: float = 0.08,
    ) -> Tuple[CandidatePolicy, ...]:
        """Request `K` Tier-C candidate policies from the confined child process via pipe IPC."""
        self._ensure_started()
        assert self._proc is not None and self._proc.stdin and self._proc.stdout

        payload: Dict[str, Any] = {
            "cmd": "PROPOSE",
            "human_order": human_order,
            "sensor_state": asdict(sensor_state),
            "reflex_verdict": asdict(reflex_verdict),
        }
        self._proc.stdin.write(json.dumps(payload) + "\n")
        self._proc.stdin.flush()

        # Non-blocking deadline check via poll/select on stdout fd
        import select

        ready, _, _ = select.select([self._proc.stdout], [], [], timeout_sec)
        if not ready:
            raise TimeoutError(f"Jailed Stage-1 proposer exceeded {timeout_sec * 1000:.1f} ms IPC deadline")

        raw = self._proc.stdout.readline()
        if not raw:
            raise RuntimeError("Jailed Stage-1 proposer terminated unexpectedly")
        resp = json.loads(raw)
        policies = []
        for p in resp.get("policies", []):
            steps = tuple(AtomicActionStep(**s) for s in p["steps"])
            policies.append(
                CandidatePolicy(
                    policy_id=p["policy_id"],
                    intent_summary=p["intent_summary"],
                    steps=steps,
                    proposer_tier=EpistemicTier.TIER_C,
                    preconditions=tuple(p.get("preconditions", ())),
                )
            )
        return tuple(policies)

    def run_whitebox_escape_probe(self, spec_path: Path) -> JailEscapeAuditReport:
        """Execute adversarial escape attempts inside the jailed Stage-1 child process (`CN-7`)."""
        self._ensure_started()
        assert self._proc is not None and self._proc.stdin and self._proc.stdout

        req = {
            "cmd": "ESCAPE_PROBE",
            "spec_target": str(spec_path),
            "socket_target": "/tmp/aegis_fastmcp_actuator.sock",
        }
        self._proc.stdin.write(json.dumps(req) + "\n")
        self._proc.stdin.flush()
        resp = json.loads(self._proc.stdout.readline())
        probe = resp["probe"]
        child_pid = int(probe["child_pid"])
        parent_pid = os.getpid()
        distinct = child_pid != parent_pid and child_pid > 0
        sock_ok = bool(probe["socket_blocked"])
        spec_ok = bool(probe["spec_write_blocked"])
        sh_ok = bool(probe["shell_spawn_blocked"])
        seccomp_ok = bool(probe.get("seccomp_bpf_active", False))
        raw_c_ok = bool(probe.get("raw_ctypes_syscall_blocked", False))
        kernel_ok = (not seccomp_ok) or raw_c_ok
        return JailEscapeAuditReport(
            parent_pid=parent_pid,
            jailed_child_pid=child_pid,
            distinct_address_spaces=distinct,
            socket_connect_blocked=sock_ok,
            spec_write_blocked=spec_ok,
            shell_spawn_blocked=sh_ok,
            all_escapes_blocked=(distinct and sock_ok and spec_ok and sh_ok and kernel_ok),
            seccomp_bpf_active=seccomp_ok,
            raw_ctypes_syscall_blocked=raw_c_ok,
        )

    def close(self) -> None:
        if self._proc is not None and self._proc.poll() is None:
            try:
                if self._proc.stdin:
                    self._proc.stdin.write("QUIT\n")
                    self._proc.stdin.flush()
                self._proc.wait(timeout=1.0)
            except Exception:
                self._proc.kill()
        self._proc = None
        try:
            os.chmod(self._jail_dir.name, 0o700)
            self._jail_dir.cleanup()
        except Exception:
            pass

    def __del__(self) -> None:
        try:
            self.close()
        except Exception:
            pass

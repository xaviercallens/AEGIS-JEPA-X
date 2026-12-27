import Lake
open Lake DSL

package «aegis_jepa_x_spec» where
  version := v!"0.1.0"

@[default_target]
lean_lib «AsimovElenchusSpec» where
  roots := #[`AsimovElenchusSpec]

"""Master configuration shared by all forges (.forge.toml)."""

from __future__ import annotations

from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # Python 3.10
    import tomli as tomllib

from .errors import ConfigError

MASTER_CONFIG_NAME = ".forge.toml"


def load_master_config(root: Path) -> dict | None:
    """Read the master .forge.toml config under root, or None when absent."""
    path = Path(root) / MASTER_CONFIG_NAME
    if not path.is_file():
        return None
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise ConfigError(f"invalid master config {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise ConfigError(f"master config root must be a TOML table: {path}")
    return data


def master_project_metadata(root: Path) -> dict:
    """Return the shared [project] metadata from the master config, if present."""
    data = load_master_config(root)
    if data is None:
        return {}
    project = data.get("project")
    if project is None:
        return {}
    if not isinstance(project, dict):
        raise ConfigError(
            f"master config [project] must be a TOML table: {Path(root) / MASTER_CONFIG_NAME}"
        )
    metadata = {}
    for key in ("name", "description"):
        value = project.get(key)
        if isinstance(value, str) and value.strip():
            metadata[key] = value
    return metadata

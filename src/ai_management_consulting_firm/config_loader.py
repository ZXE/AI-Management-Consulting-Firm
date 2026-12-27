from pathlib import Path
import json5

ROOT = Path(__file__).resolve().parents[2]

def _read(path):
    try:
        return json5.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise ValueError(f"Cannot load {path.name}: {e}") from e

def load_config(root=ROOT):
    crew = _read(root / "crew.jsonc")
    agents = {n: _read(root / "agents" / f"{n}.jsonc") for n in crew["agents"]}
    tasks = {n: _read(root / "tasks" / f"{n}.jsonc") for n in crew["tasks"]}
    done = []
    for name, t in tasks.items():
        if t["agent"] not in agents:
            raise ValueError(f"{name}: unknown agent {t['agent']}")
        if any(c not in done for c in t["context"]):
            raise ValueError(f"{name}: context must name earlier tasks")
        done.append(name)
    if crew["process"] != "sequential":
        raise ValueError("Only the sequential process is supported")
    return crew, agents, tasks

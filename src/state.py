from dataclasses import dataclass
from pathlib import Path
import json
from typing import Dict, Any

@dataclass
class SessionState:
    index: int
    labels: Dict[str, Any]  # id -> label payload

def load_state(path: str) -> SessionState:
    p = Path(path)
    if not p.exists():
        return SessionState(index=0, labels={})

    data = json.loads(p.read_text(encoding="utf-8"))
    return SessionState(index=int(data.get("index", 0)), labels=data.get("labels", {}))

def save_state(path: str, state: SessionState) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)

    data = {"index": state.index, "labels": state.labels}
    p.write_text(json.dumps(data, indent=2), encoding="utf-8")

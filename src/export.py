import json
from pathlib import Path
from typing import Dict, Any, List

def export_jsonl(items: List[Dict[str, Any]], labels: Dict[str, Any], out_path: str) -> None:
    p = Path(out_path)
    p.parent.mkdir(parents=True, exist_ok=True)

    with p.open("w", encoding="utf-8") as f:
        for item in items:
            item_id = str(item.get("id"))
            record = {
                "id": item.get("id"),
                "text": item.get("text"),
                "annotation": labels.get(item_id)
            }
            f.write(json.dumps(record, ensure_ascii=False) + "\n")

    print(f"✅ Exported JSONL to: {p.resolve()}")

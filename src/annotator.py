from typing import Dict, Any, List
from src.state import SessionState, save_state

LABELS = ["safe", "unsafe", "needs_review"]

def prompt_label(item: Dict[str, Any]) -> Dict[str, Any]:
    print("\n" + "=" * 60)
    print(f"ID: {item.get('id')}")
    print(f"TEXT: {item.get('text')}")
    print("=" * 60)

    print("Choose label:")
    for i, lbl in enumerate(LABELS, start=1):
        print(f"  {i}) {lbl}")

    while True:
        choice = input("Enter 1/2/3 (or 'q' to quit): ").strip().lower()
        if choice == "q":
            return {"_quit": True}

        if choice in ["1", "2", "3"]:
            label = LABELS[int(choice) - 1]
            note = input("Optional note (press Enter to skip): ").strip()
            return {"label": label, "note": note}

        print("Invalid input. Try again.")

def run_annotation_loop(items: List[Dict[str, Any]], state: SessionState, state_path: str) -> SessionState:
    while state.index < len(items):
        item = items[state.index]
        item_id = str(item.get("id"))

        result = prompt_label(item)
        if result.get("_quit"):
            print("💾 Saving progress and quitting...")
            save_state(state_path, state)
            return state

        state.labels[item_id] = result
        state.index += 1
        save_state(state_path, state)

        print(f"✅ Saved label for item {item_id}. Progress: {state.index}/{len(items)}")

    print("🎉 Done! All items labeled.")
    save_state(state_path, state)
    return state

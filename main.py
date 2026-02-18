import argparse
from src.io_utils import read_jsonl
from src.state import load_state
from src.annotator import run_annotation_loop
from src.export import export_jsonl

def main():
    parser = argparse.ArgumentParser(description="Text Annotation CLI (Python)")
    parser.add_argument("--input", default="data/sample_texts.jsonl", help="Input JSONL file")
    parser.add_argument("--state", default="outputs/session_state.json", help="Path to saved session state")
    parser.add_argument("--export", default="outputs/annotations.jsonl", help="Path to export annotations JSONL")
    args = parser.parse_args()

    items = read_jsonl(args.input)
    state = load_state(args.state)

    print(f"Loaded {len(items)} items.")
    print(f"Resuming at index {state.index}.")

    state = run_annotation_loop(items, state, args.state)

    export_jsonl(items, state.labels, args.export)

if __name__ == "__main__":
    main()

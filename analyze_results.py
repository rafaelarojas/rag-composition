from pathlib import Path
import argparse
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
from ragstudy.analysis import load_jsonl, write_analysis

parser = argparse.ArgumentParser(description="Recompute summaries from saved raw results without API calls.")
parser.add_argument("results_dir", type=Path, help="Directory containing raw_results.jsonl")
args = parser.parse_args()
rows = load_jsonl(args.results_dir / "raw_results.jsonl")
status = write_analysis(rows, args.results_dir)
print(status)

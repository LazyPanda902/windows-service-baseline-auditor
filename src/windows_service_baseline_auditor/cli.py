import argparse,json
from pathlib import Path
from .core import InputError,audit_document,format_text
def main():
    p=argparse.ArgumentParser(); p.add_argument("input",type=Path); p.add_argument("--format",choices=("text","json"),default="text"); a=p.parse_args()
    try: report=audit_document(json.loads(a.input.read_text(encoding="utf-8")))
    except (OSError,json.JSONDecodeError,InputError) as e: print(f"input error: {e}"); return 2
    print(json.dumps(report,indent=2,sort_keys=True) if a.format=="json" else format_text(report)); return 0 if report["finding_count"]==0 else 1
if __name__=="__main__": raise SystemExit(main())

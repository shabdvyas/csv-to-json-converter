"""CSV to JSON Converter - convert a CSV file to pretty-printed JSON.
Usage:
    python3 csv_to_json_converter.py --demo
    python3 csv_to_json_converter.py input.csv output.json
    python3 csv_to_json_converter.py          # interactive mode
"""
import csv, json, sys
from pathlib import Path

def _smart_value(text):
    text = text.strip()
    if text == "":
        return None
    if text.lower() in ("true", "false"):
        return text.lower() == "true"
    try:
        return int(text)
    except ValueError:
        pass
    try:
        return float(text)
    except ValueError:
        return text

def convert_file(input_path, output_path, typed=True):
    with open(input_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            raise ValueError("CSV file is empty or has no header row")
        rows = [{k: (_smart_value(v) if typed and v is not None else v) for k, v in row.items()} for row in reader]
    Path(output_path).write_text(json.dumps(rows, indent=2, ensure_ascii=False), encoding="utf-8")
    return len(rows), reader.fieldnames

def demo():
    Path("demo.csv").write_text("name,age,city\nShabd,16,Sagwara\nMridul,16,Udaipur\n", encoding="utf-8")
    rows, fields = convert_file("demo.csv", "demo.json")
    print("CSV to JSON Converter - demo")
    print(f"  Wrote {rows} records, columns: {', '.join(fields)}")
    print(Path("demo.json").read_text(encoding="utf-8").strip())

def interactive():
    print("CSV to JSON Converter")
    try:
        src = input("Input CSV file: ").strip()
        dst = input("Output JSON file: ").strip() or "output.json"
        rows, fields = convert_file(src, dst)
        print(f"Done: {rows} records written to {dst} (columns: {', '.join(fields)})")
    except Exception as e:
        print(f"Error: {e}")

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if "--demo" in argv:
        demo(); return 0
    if len(argv) == 2:
        try:
            rows, fields = convert_file(argv[0], argv[1])
            print(f"Done: {rows} records written to {argv[1]} (columns: {', '.join(fields)})"); return 0
        except Exception as e:
            print(f"Error: {e}"); return 1
    if len(argv) == 1 and argv[0] in ("-h", "--help"):
        print(__doc__); return 0
    interactive(); return 0

if __name__ == "__main__":
    raise SystemExit(main())

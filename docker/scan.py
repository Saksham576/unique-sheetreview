import argparse

from unique_sheetreview import scan

parser = argparse.ArgumentParser(description="Scan CSV or Excel data")
parser.add_argument("file")
parser.add_argument("--output", help="write a marked review copy")
parser.add_argument("--required", action="append", default=[], metavar="COLUMN")
parser.add_argument("--unique", action="append", default=[], metavar="COLUMN")
args = parser.parse_args()
report = scan(args.file, required=args.required, unique=args.unique)
print(report)
if args.output:
    report.save_review_copy(args.output)

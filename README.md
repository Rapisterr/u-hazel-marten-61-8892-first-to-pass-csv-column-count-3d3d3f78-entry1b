# First to pass: CSV column count

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/Rapisterr/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78-entry1b/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/Rapisterr/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78-entry1b/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

Entry for the [make.fun bounty](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78): count the CSV fields on every line of the input file, where commas inside double quotes do not separate fields and a doubled double-quote inside a quoted span stays inside it.

The program works on raw bytes. Lines end only at a line feed, empty lines count as one field, and each output line is the field count for the matching input line. Quoted spans are stripped with a single regular expression pass over the whole file, so commas left behind are exactly the field boundaries; this keeps a 12 MB input comfortably within the time cap.

## Run

Place one `<id>.in` file in `/input`, then run:

```sh
python3 main.py
```

The result is written to `/output/<id>.out` (the directory is created if needed), with nothing printed to stdout.

# CSV to JSON Converter

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![CLI](https://img.shields.io/badge/Type-CLI-orange)

Convert a CSV file into pretty-printed JSON.

## Features
- Converts CSV rows to a JSON list of objects
- Smart typing: numbers become numbers, `true`/`false` become booleans, empty cells become `null`
- Pretty-printed output with 2-space indent
- Clear errors for empty files and missing headers

## How to Run
```bash
python3 csv_to_json_converter.py --demo
python3 csv_to_json_converter.py input.csv output.json
python3 csv_to_json_converter.py
```

## Example output
```
CSV to JSON Converter - demo
  Wrote 2 records, columns: name, age, city
[
  {
    "name": "Shabd",
    "age": 16,
    "city": "Sagwara"
  },
  {
    "name": "Mridul",
    "age": 16,
    "city": "Udaipur"
  }
]
```

## Author
Shabd Vyas

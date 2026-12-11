# CSV to Excel — Delivery Tracking

Python/Flask web utility that turns a tracking CSV into a formatted Excel report.

## Workflow
1. Upload a tracking CSV and optionally a separate driver-reference workbook.
2. Validate encoding, delimiter, headers and row shape.
3. Inspect available dates and choose one or multiple days (or a date range).
4. Normalize driver identifiers and map them to display names.
5. Build the report workbook and a detail sheet for additional source fields.
6. Show unmatched identifiers and allow the generated workbook to be downloaded.

## Setup
- Python 3.10+ (use the version required by the current dependencies).
- Create a virtual environment and install `requirements.txt`.
- Keep approved Excel templates/reference data in the local `assets/` folder.
- Run `jalankan.bat` or start the Flask app using Python as described in the setup notes.
- Run tests with `python -m unittest discover -s tests -v`.

## Local input files
Real driver/employee reference workbooks, customer tracking exports and production templates are not included in this public repository. Add only approved synthetic test files to Git. Do not commit real employee, driver, customer or route data.

## Design
See [DESIGN_NOTES.md](DESIGN_NOTES.md) for the sanitized design summary and [UPSTREAM_README.md](UPSTREAM_README.md) for the original source repository README.

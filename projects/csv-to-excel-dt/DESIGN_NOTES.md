# Design Notes — Sanitized

The original design uses a Flask upload/inspect/process/download flow.

## Processing principles
- Detect and validate common CSV encodings and delimiters.
- Reject malformed files and inconsistent row widths with readable errors.
- Validate required fields before transforming data.
- Allow an identifier-to-name reference workbook to be uploaded optionally.
- Normalize numeric-looking identifiers carefully, including leading-zero differences.
- Let the user select dates found in the CSV.
- Sort selected rows chronologically in reverse order based on the event timestamp.
- Generate a report sheet and preserve auxiliary source fields in a linked detail sheet.
- Do not modify the original template or source files.
- Clearly report unmatched identifiers rather than silently assigning an incorrect name.

## Safety and correctness
- Use synthetic CSV and workbook fixtures in tests.
- Do not commit live employee/customer/driver reference files.
- Check output totals, sort order, formulas/styles and the detail-sheet link before release.
- Keep uploads temporary and enforce a size/row limit.
- Deploy behind an appropriate production server and access controls; the included development server is for local testing.

## Migration note
This folder was copied from the canonical project repository. Some original design/source notes that included real sample identifiers, employee names and outlet examples were deliberately not copied into this public knowledge base.

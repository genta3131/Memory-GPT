# Sales / Backup Data Reconciliation — Notes

## Goal
Compare main and backup SO/DO exports to find records missing in either direction, duplicates and field mismatches. The source workbooks contained operational data and are not copied here.

## Generic COUNTIFS existence check
Adapt key columns to the current workbook:
```excel
=IF(COUNTIFS(Backup!$A:$A,A2,Backup!$B:$B,B2,Backup!$C:$C,C2)>0,"FOUND","MISSING")
```
- `>0`: at least one matching record.
- `>1`: more than one match, useful for duplicate detection.
For duplicates within one sheet, compare the chosen key fields against the whole table and test whether the count is greater than 1.

## Important lessons
- Confirm the key-column mapping before copying formulas. Excel may accept a formula with the wrong columns.
- External workbook links may prompt to open/update the linked workbook; confirm file and sheet names.
- Blank results may come from formula-fill errors, missing values, data types, spaces or mismatched ranges.
- A duplicate key is not always a duplicate full row. Define whether uniqueness means the business key or every field.
- Dates, numeric-looking text, leading zeros and blank cells must be normalized deliberately.
- Counts changed during troubleshooting. Recompute from the latest workbook before taking action.

## Safe workflow
1. Keep read-only copies of both source files.
2. Confirm period, sheet names, headers and row granularity.
3. Define a unique key with the data owner.
4. Normalize spaces, date formats and text/number types in helper columns.
5. Compare both directions.
6. Report missing, duplicate and mismatch categories separately.
7. Review edge cases before changing any production data.

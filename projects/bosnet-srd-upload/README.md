# BOSNET / SRD SO & DO Upload — Sanitized Workflow

This is a conceptual companion to the original operational SOP. Private server locations, hostnames/IPs, credentials, exact schedules and company-specific access steps are intentionally omitted. Retrieve these only from an authorized internal SOP.

## Bulk SO/DO backup workflow
1. Sign in to the distribution application with an account authorized to export.
2. Open the sales/distribution area.
3. Choose Sales Order (SO) or Delivery Order (DO).
4. Apply the requested period/filter and verify it before export.
5. Export and preserve the original header and column order.
6. For large exports, split into CSV parts of at most 1,000 **data rows** per file. Repeat the header if required by the receiving process. Ensure every source row appears exactly once.
7. Connect to the server in FileZilla using credentials from the authorized administrator. Validate the host key/fingerprint on first connection.
8. Navigate to the approved backup folder for the selected type: SO or DO. Never mix them.
9. Upload all parts. Check filenames, sizes and successful transfer status.
10. Open the authorized SRD page and run its **Upload Data** action to process staged files.
11. Verify SRD processing status. FileZilla success alone does not prove SRD processed the data.

## Manual SO workflow
Manual SO upload is separate and request-driven. Confirm the Sales request and exact salesperson/order identifier, validate the file, then use the approved manual-SO destination from the current internal SOP. Do not overwrite files without approval. Confirm transfer before notifying the requester.

## Safety controls
- Verify type, date range, filters, row counts, headers, filenames and target folder.
- Do not alter the source export unless an approved transformation is documented.
- Do not delete, move or overwrite previous files without authorization.
- After timeouts, inspect the queue and remote folder before retrying.
- Keep credentials out of GitHub, docs, chat and screenshots.
- Record request, filenames, timestamp, destination category, transfer result and SRD result as required by policy.

## Flow distinction
```text
Bulk: Export SO/DO -> Validate -> Split CSV (<= 1,000 rows) -> FileZilla staging -> SRD Upload Data -> Verify processing
Manual: Sales request -> Identify exact SO -> Validate file -> Approved manual destination -> FileZilla -> Verify transfer
```

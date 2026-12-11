# Memory — User Context

Last consolidated: 11 December 2026. This is a continuity note, not a full transcript.

## Communication and work preferences
- Main language: Indonesian. Explain unfamiliar technical concepts in practical, beginner-friendly language.
- Prefer concrete examples and Windows-friendly commands for PC, terminal, setup and troubleshooting tasks.
- When working on existing projects, preserve working versions and avoid overwriting without checking.
- The user often asks for reusable Markdown documentation, SOPs, scripts, prompts and project notes.
- Excel preferences discussed include comma-separated formula arguments and correct CSV delimiter handling.

## Technical learning context
The user is building practical IT Support / IT & ERP skills in a distribution-business environment. Recurring areas:
- Windows setup, updates, backup/recovery, PowerShell, CMD/BAT, drivers, SDKs and build tools.
- Linux/server basics, networking, LAN/Wi-Fi, access control, SSH/SFTP, web servers, logs, monitoring and restore.
- SQL, relational databases, safe data cleanup, backup/restore and DBeaver.
- Python, PHP, Rust, JavaScript/TypeScript, APIs, frameworks and current documentation.
- ERP and distribution workflows: SAP, BOSNET, mobile order/collection, order-to-delivery and support operations.
- GitHub, Codex Desktop, Remotion, Docker/WSL2, automation and animation workflows.

## Work context (sanitized)
The user has documented practical internship/learning in IT support and ERP for a distributor. Exact company identity, personnel names, branch addresses, server names/IPs, internal paths, credentials, customer/employee records and proprietary database details are intentionally omitted from this public repository.

Recurring work themes:
- Exporting and preparing Sales Order (SO) and Delivery Order (DO) data.
- CSV/Excel reports and reconciliation between operational and backup data.
- Delivery Tracking reports, driver lookup, call-plan cleanup and validation.
- Learning Mobile Collection processes and checking field-app issues.
- LAN cabling/crimping, Wi-Fi/access points, CCTV cabling, PC setup and hardware support.
- Writing support SOPs and understanding order-to-delivery processes.

## Continuity notes
- CSV-to-Excel DT is a Python/Flask utility. It reads tracking CSV, offers date selection, resolves driver identifiers using a user-provided workbook, generates formatted Excel and reports unmatched IDs.
- Bulk BOSNET/SRD backup workflow: export SO or DO, verify filters, split large CSV files into parts of no more than 1,000 data rows with original columns preserved, upload to the matching approved server folder with FileZilla, then run the authorized SRD Upload Data action and verify processing. Manual SO is a separate request-driven flow. Internal paths and schedules are intentionally not retained here.
- Reconciliation work used COUNTIFS for exists/missing/duplicate detection. Recompute latest counts from current workbooks; old counts and data files changed during troubleshooting.
- Mobile Collection learning covers field hand-off, payment outcomes and A/R validation. Internal table names/status codes are excluded.
- Kamar Nomor 13 has saved Markdown for Episodes 2–4. Episode 5 was requested in chat but a standalone saved file was not found in the Library snapshot used for migration.
- A transparent TikTok-style watermark was requested for `@swanletoys`; PNG assets remain in the ChatGPT Library and were not copied here.

## Do not infer
This note is not a complete ChatGPT export. Do not guess missing source files, credentials, network details or production procedures.

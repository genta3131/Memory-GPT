# Security and Data Handling

This repository is **public**. Assume every committed file can be read, copied, indexed and retained by others.

## Never commit
- Passwords, tokens, API keys, private keys, SSH keys, cookies or connection strings.
- Internal server IPs/hostnames, exact filesystem paths, VPN details or access instructions that expose a company environment.
- Customer, employee, driver, salesperson or outlet data.
- Production exports, backups, SQL dumps or real CSV/XLSX source data.
- Proprietary database schemas, detailed emergency runbooks or internal SOPs without explicit approval.
- Personal identity documents and private account data.

## Safer alternatives
- Replace real datasets with synthetic examples.
- Put local secrets in environment variables or ignored local config files.
- Generalize organization-specific procedures.
- Keep internal SOPs in an approved private repository.
- Review Git diffs and hidden files before committing.
- If a secret is committed, revoke/rotate it; deleting a file does not remove its Git history.

## Local-only project files
The DT app may need organization-supplied Excel templates and driver references. Keep these local and out of Git unless synthetic and approved:
- `assets/*.xlsx`, `assets/*.xls`, `assets/*.csv`
- `.env`, credentials, generated reports and temporary uploads.

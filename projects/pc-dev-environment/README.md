# Windows PC and Developer Environment — Notes

## Docker and WSL2
- Docker Desktop on Windows commonly relies on WSL2 or Windows virtualization features.
- Enabling optional Windows features and installing WSL may require elevated PowerShell and a restart.
- A per-user installer may not be able to enable machine-wide features; use the administrator-approved installation path.
- Understand image, container, volume, port mapping and VM differences.

## CPU architecture
- AMD64 / x86_64 is the common 64-bit x86 architecture; it is not limited to AMD CPUs.
- ARM64 is the 64-bit ARM architecture.
- Choose installers and container images compatible with the machine and target.

## Windows developer components
- Visual Studio Build Tools supply compilers/build utilities used by native dependencies.
- Windows SDK supplies Windows headers, libraries and development utilities.
- Install only required components.

## DBeaver and profiles
- Saved connections and SQL scripts may be stored separately.
- Before a Windows upgrade or migration, back up DBeaver workspace/settings using its supported export workflow.
- Treat passwords, connection URLs, hosts and user names as sensitive. Never upload connection profiles or credential exports to a public repository.

## Backup before Windows upgrade
1. Copy irreplaceable user files to separate trusted storage.
2. Back up important app-specific settings and DB tools.
3. Keep installers, license info and recovery keys securely.
4. Create a tested recovery option, such as an organization-approved image/backup.
5. Verify a sample restore before updating the OS.

## Wi-Fi troubleshooting
When only one PC slows down, compare signal quality, band, adapter driver/power settings, VPN/proxy/WARP configuration and browser-vs-system behaviour. Change one variable at a time.

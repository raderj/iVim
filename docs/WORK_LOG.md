# Work log

## 2026-12-02 PT — baseline setup

- Created public fork `raderj/iVim` from `terrychou/iVim` using GitHub's fork UI.
- Cloned source; confirmed baseline `d09cbb5f47e9088bbbcc32bb2f43834f4a0cf880`.
- Inspected keyboard resize chain; diagnosis remains unconfirmed.
- Found official release v1.0 with Frameworks.tar.gz and Resources.tar.gz.
- Downloaded and inspected archives: 24 framework directories; no archive symlinks;
  SHA-256 pins recorded in bootstrap script. Binary inspection found device-only
  ARM slices. The plan's initial simulator build is blocked by binary availability.
- Copied upstream iVim scheme into xcshareddata for command-line discovery.
- Corrected four project references from ../frameworks/ to Frameworks/.
- Added compile-only workflow with no secrets, no signing, 20-minute timeout,
  3-day diagnostic retention, and docs excluded from push triggers.
- Added provider-neutral handoff and Claude entrypoint. No private notes/configs
  were imported; no user-device or file operations performed.

### Validation status

Local validation and GitHub run results will be appended below. Linux cannot run
Xcode; local syntax/source checks must not be reported as an iOS build success.

- Local checks passed: Python compilation, shell syntax, shared-scheme XML parsing.
- Bootstrap exercised in a temporary directory using both pinned archives: expected
  files extracted; deliberately corrupt cached archive was rejected.

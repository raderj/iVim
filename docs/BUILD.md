# Reproducing the build-feasibility probe

## Baseline

- Upstream: https://github.com/terrychou/iVim
- Pinned starting commit: `d09cbb5f47e9088bbbcc32bb2f43834f4a0cf880` (2020-12-30 UTC).
- Fork: https://github.com/raderj/iVim, branch `master`.
- Upstream project marketing version: 2.15. Do not assume App Store parity.
- Official dependencies: https://github.com/terrychou/iVim/releases/tag/v1.0
- Dependencies are excluded from git; script downloads and verifies SHA-256.
- Both assets' hashes were measured from the official release on 2026-12-02 PT;
  they are reproducibility pins, not publisher-provided signatures.

## Commands

```sh
git clone https://github.com/raderj/iVim.git
cd iVim
python3 scripts/bootstrap-dependencies.py
# On macOS with this Xcode installed:
export DEVELOPER_DIR=/Applications/Xcode_16.4.app/Contents/Developer
bash scripts/build-device.sh
```

Dependency extraction is staged and published only after completion. A hidden
`.ivim-upstream-v1.0.sha256` marker records the archive hash. Existing directories
with a matching marker are retained; unmarked or mismatched directories cause a
non-destructive stop. Inspect such a directory and move it aside to a separate
backup location before retrying. The marker records successful extraction, not a
fresh integrity check of every extracted file. The cached archive is hash-checked
on every run.

Each build invocation creates a distinct
`build/device-build-<UTC timestamp>-<process ID>.xcresult`, so local retries do not
fail merely because an earlier result bundle exists. `build/device-build.log` and
`build/xcode-version.txt` describe the latest invocation; retain earlier logs
separately when needed.

CI: Actions > Build feasibility > Run workflow, branch master. A relevant source
push also triggers one job. Standard `macos-15-intel`, Xcode 16.4, 20-minute limit,
3-day diagnostic artifact retention. No secret or Apple login is needed.
Record the exact image version from the run; the hosted OS image itself can change.
If Xcode 16.4 disappears, explicitly select/document a supported replacement.

## What this proves and does not prove

This is an unsigned `generic/platform=iOS` arm64 compile probe. It does not install
an app, test a phone, or prove keyboard behavior. The iOS 15 deployment target is
an invocation override so modern Xcode can attempt the old project; upstream
settings are otherwise retained. Public binaries contain device slices, not
simulator slices: do not claim simulator readiness from this build.

The shared scheme is copied from upstream's per-user scheme. Four author-local
`../frameworks/` references are normalized to `Frameworks/`, consistent with
upstream release instructions. `catimg.framework` is an unused project reference,
not present in the release; `catimg_ios.framework` is embedded and present.

Before phone distribution: isolate main/share bundle identifiers, App Group and
iCloud containers, remove original team settings, sign under the owner's team,
and verify framework code-signing/architecture packaging. Do not distribute this
unsigned baseline as an installable IPA. Modern simulator compatibility requires
separately built simulator libraries or a clearly scoped diagnostic harness.

## Results and evidence

Use `docs/WORK_LOG.md` and `HANDOFF.md` for actual run status. Download diagnostic
artifacts promptly (expire after 3 days); commit only short, non-sensitive failure
summaries under docs. A successful build is not an acceptance-test pass.

Each run's artifact is named `feasibility-<run_id>` and contains the latest text
build log, environment/architecture records, and Xcode result bundle. Open the
run's Summary page and download it under Artifacts. With an independently
authenticated GitHub CLI, for example:

```sh
gh run view 47048146442 --repo raderj/iVim
# Only after a completed failure:
gh run view 47048146442 --repo raderj/iVim --log-failed
gh run download 47048146442 --repo raderj/iVim --dir /tmp/ivim-run-47048146442
```

Inspect the latest run before dispatching another: the concurrency policy cancels
an older active run on the same branch. The example ID above is run #4; use the
latest ID recorded in HANDOFF/WORK_LOG when continuing.

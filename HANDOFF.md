# iVim keyboard repair — handoff

Last updated: 2026-12-02 (America/Los_Angeles).

## Goal

Fix the keyboard covering Vim's command line on a newer iPhone, preserving existing
Vim workflow and compatibility with the Sun Keys third-party keyboard. Build/test
through GitHub Actions; eventually install an independently identified test app.

## Current state

- Public fork created: https://github.com/raderj/iVim
- Upstream baseline `d09cbb5f47e9088bbbcc32bb2f43834f4a0cf880`.
- Source, shared build scheme, checksum-pinned dependency bootstrap and bounded
  unsigned-device feasibility workflow prepared.
- No app installed, no signing set up, no keyboard source changes yet.
- No successful Xcode build or keyboard reproduction recorded yet. See WORK_LOG
  for the latest run results; update this statement when results become available.

## Findings that change the plan

1. Public source is old (project 2.15); README warns of App Store divergence.
2. Missing binary frameworks are available in upstream release v1.0, not git.
3. The release binaries are ARM iOS-device libraries, not simulator libraries.
   Thus the first build is a device compile, not a runnable simulator test.
4. The keyboard handler changes root-view height and separately applies safe areas.
   Layout-guide based editor sizing is a candidate, not a proven fix.
5. Existing Xcode tests are starter scaffolding, not meaningful regression tests.

## Read in order

1. AGENTS.md (scope/data/cost rules; applicable to Claude, Codex, humans)
2. docs/WORK_LOG.md (what actually ran)
3. docs/BUILD.md (commands and build limitations)
4. docs/DEPENDENCIES.md (asset provenance and architecture)
5. docs/KEYBOARD_REPAIR.md (source map and hypotheses)
6. docs/ACCEPTANCE_TESTS.md (definition of done)

## Immediate next step

Run/inspect the Build feasibility workflow, resolve its first reproducible build
error without changing Vim behavior, and log the result. When baseline compilation
works, establish reproduction/instrumentation and resolve simulator dependencies
or use a separately signed diagnostic phone build. Avoid feature deletion as a
build shortcut.

## Handoff prompt for Claude or another developer

Continue https://github.com/raderj/iVim. Read AGENTS.md, HANDOFF.md and WORK_LOG.md
before editing. Verify current HEAD and Actions status. First establish a baseline
unsigned iOS device build; official dependency assets are pinned by SHA-256. They
lack simulator slices. Then reproduce and fix keyboard/editor overlap while
preserving Vim behavior. Use synthetic documents and isolated app identity; keep
private files and signing data out of the public repo. Update the handoff after
each meaningful step. Report compilation, simulator checks, and phone validation
separately. Do not claim a fix from code inspection alone.

# iVim keyboard repair — handoff

Last updated: 2026-12-02 (America/Los_Angeles).

**Current priority: resolve the source-version gap before further app patches.**
The user challenged proceeding from public 2.15 while running 2.55. Keyboard
implementation is paused. A successful build of this fork does not reproduce or
repair the installed app. See [SOURCE_STATUS.md](docs/SOURCE_STATUS.md).
The user-authorized source request was sent to the maintainer on 2026-12-02 PT;
no reply has been received as of this update.

## Goal

Fix the keyboard covering Vim's command line on a newer iPhone, preserving existing
Vim workflow and compatibility with the Sun Keys third-party keyboard. Build/test
through GitHub Actions; eventually install an independently identified test app.

## Current state

- Public fork created: https://github.com/raderj/iVim
- Upstream baseline `d09cbb5f47e9088bbbcc32bb2f43834f4a0cf880`.
- Source, shared build scheme, checksum-pinned dependency bootstrap and bounded
  unsigned-device feasibility workflow published and exercised on GitHub.
- No app installed, no signing set up, no keyboard source changes yet.
- Unsigned iOS-device compilation succeeded. No simulator or phone test, keyboard
  reproduction, installation, or layout fix has happened.
- First hosted build failed on Objective-C `BOOL` leaking into plain C through
  `gui_ios.pro`. The declaration is now guarded by `__OBJC__`. Run #4 passed that
  point and found a legacy terminal callback cast; that cast is now omitted on iOS.
- Successful compile: [run #5](https://github.com/raderj/iVim/actions/runs/47048876084),
  source commit `499d355135ec1d4cf7b8a22cb3ac854b4155471a`, Xcode 16.4 / iOS 18.5 SDK.
  This does not establish behavior on the user's iOS 27.2.1 runtime.
- Build scripts now refuse incomplete dependency directories and keep separate
  result bundles for local retries. `docs/BUILD.md` explains the completion marker.

## Access and reproduction record

- This session's GitHub integration could read the fork but returned 403 on writes.
  All changes were published through GitHub's authenticated web editor and fetched
  back for byte comparison. A new assistant should use its own authorized GitHub
  access; no credentials are stored in this repo or the workspace.
- User confirmed installed **iVim 2.55** and **iOS 27.2.1**; the overlap occurs with
  **both Apple's built-in keyboard and Sun Keys**. The public 2.15 source therefore
  differs from the affected app. Do not claim reproduction from source inspection.
- User also confirmed the overlap persists after the suggested launch with
  `-u NONE`. This makes their vimrc an unlikely sole cause; it does not establish
  which app or OS layout code is responsible. This remains user-reported testing.
- Still record exact phone model, Sun Keys build, orientation, accessory-bar and
  keyboard-height settings when running the device reproduction checklist.

## Findings that change the plan

1. Public source is old (project 2.15); README warns of App Store divergence.
   The version field is stale relative to some public 2020 changes: do not treat
   this snapshot as an exact tagged App Store 2.15. See the feature comparison
   in docs/SOURCE_STATUS.md. No exact 2.15-to-2.55 code diff is available.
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

Find source corresponding to 2.55 or establish whether the maintainer can provide
it. No matching public source was located in the initial official-source check;
upstream issue #281 raises the same concern and has no reply. Do not silently
continue this as though it were a patch to 2.55. If matching source cannot be
obtained, explain the feature/regression cost of maintaining an older fork before
choosing that materially different route with the user. The build setup remains
available if that route is chosen. Do not contact anyone without user instruction.
The initial maintainer email has now been sent with explicit user authorization;
do not duplicate it. Check for a response when continuing this task.

## Handoff prompt for Claude or another developer

Continue https://github.com/raderj/iVim. Read AGENTS.md, HANDOFF.md and docs/WORK_LOG.md
before editing. Verify current HEAD and Actions status. First locate source
matching the installed iVim 2.55, or resolve the source-version decision
with the user. The older 2.15 fork already compiles unsigned on GitHub (run #5),
but keyboard work is paused and simulator libraries are missing. Read
docs/SOURCE_STATUS.md before proposing further app changes. Use synthetic
documents and isolated app identity for any later testing; keep
private files and signing data out of the public repo. Update the handoff after
each meaningful step. Report compilation, simulator checks, and phone validation
separately. Do not claim a fix from code inspection alone.

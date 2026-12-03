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

### First hosted build

- All 14 published setup files were fetched back from GitHub and matched local
  bytes. GitHub integration reads work but writes returned 403; publishing used
  GitHub's authenticated web editor. No credential was copied into the workspace.
- Run: https://github.com/raderj/iVim/actions/runs/47047631121
- Commit: `ca6cdee468423ee1e974853abf6fd353e3bd897f`.
- Runner image macos-15 `20260824.0482.1`; Xcode 16.4 (16F6), iPhoneOS 18.5 SDK.
- Dependency download, SHA-256 checks, architecture inventory and share-extension
  compilation succeeded. Overall build failed, exit 65.
- First failure: `vim/src/proto/gui_ios.pro:96` exposes Objective-C `BOOL` to plain
  C compilation via xdiff's include chain (`-Wimplicit-int`). All callers of
  `enumerate_bufs_with_corrected` are Objective-C (`gui_ios.m`, `scenes_keeper.m`).
- Compatibility correction: guard only this declaration with `__OBJC__`, retaining
  its exact signature for Objective-C callers. No behavior or keyboard changes.
  A new hosted compile is required to validate the correction.

### Repeat-build hardening

- Dependency extraction now stages output, records the pinned archive hash in a
  completion marker, then renames the completed directory into place. Existing
  unmarked/mismatched directories are refused without changing them.
- Each build invocation has a timestamp/PID result-bundle name. The existing
  workflow artifact glob retains these bundles; latest text logs keep their names.
- Local validation: both official archives extracted and reused; corrupt cache,
  unmarked partial directory, and mismatched marker rejected. Injected extraction
  failure left no final directory and cleaned staging. Two mocked xcodebuild
  invocations selected distinct result paths. Python AST, Bash syntax and whitespace
  checks passed. Mock checks are not Xcode compilation.
- Runs #2 (`47048013226`) and #3 (`47048125656`) were automatically cancelled by
  newer source commits. Run #4 (`47048146442`) tests the combined compatibility
  correction and retry improvements at `c0aefb5733731451a834258f6ea0106f979f72e8`.

### Second compiler compatibility issue

- Run #4 completed with exit 65. The prior BOOL error is absent; compilation
  proceeded to `term.c`, where three tputs calls failed type checking.
- iVim's bundled `termlib.pro` and `termlib.c` declare a `void(unsigned int)`
  callback, matching `out_char_nf`. The legacy `TPUTSFUNCAST` macro unnecessarily
  cast it to `int (*)()`, which modern Clang rejects.
- Correction: on `FEAT_GUI_IOS`, use the callback directly. Other platforms retain
  their existing handling. This preserves the terminal output implementation.
  A new hosted compile is required; no keyboard behavior has been changed.
- Run #5: https://github.com/raderj/iVim/actions/runs/47048876084 at source commit
  `499d355135ec1d4cf7b8a22cb3ac854b4155471a` checks that callback correction.

### User-confirmed reproduction environment

- Installed iVim app: **2.55**. iOS: **27.2.1**.
- Command-line overlap occurs with **both Apple's built-in keyboard and Sun Keys**.
- These are user-reported observations, not an automated or direct device test.
  Public source identifies itself as 2.15, so App Store parity is not established.

### Successful compilation and source-version pause

- Run #5 completed successfully, including unsigned device compile, diagnostic
  upload and cleanup. Log contains `** BUILD SUCCEEDED **`.
- Source commit: `499d355135ec1d4cf7b8a22cb3ac854b4155471a`.
- Artifact: `feasibility-47048876084`, 259,613 bytes, ID `15690929470`, 3-day retention.
- This proves compilation only. No simulator/phone test or keyboard fix exists.
- User asked whether work was starting forty builds behind the installed app.
  Acknowledged public source's 2.15 label versus installed 2.55, clarified that
  version labels do not establish a build count, and paused further app patches.
- Checked upstream branches, tags and release metadata. No 2.55 source found.
  Issue #281, "GitHub Lags App Store", asks this exact question and remains open
  with zero comments. Source provenance is now the next gate, ahead of layout work.
- Added SOURCE_STATUS.md so a successor does not interpret this fork as the
  source of the installed app. No maintainer contact was made.

### Clean configuration result and version comparison

- User answered yes when asked whether overlap remained after launching the
  installed app with `-u NONE`. Recorded as user-reported, not a direct device test.
  This makes vimrc an unlikely sole cause, without proving an app/OS root cause.
- Compared official App Store version history with the public tree and GitHub
  commits API. Expanded SOURCE_STATUS.md with a feature map and source limits.
- Project version 2.15 was set in February 2020; May 2020 code changes are present,
  while the last December commit only changes README. The snapshot is not proven
  identical to a particular App Store 2.15 build. Local history is shallow; path
  history conclusions were checked through GitHub, not inferred from its boundary.
- No matching 2.55 source was found; exact code diffs remain unavailable. No app
  source changed, no build launched, no maintainer contacted. Keyboard work stays
  paused pending the source-version decision.

### Maintainer source request sent

- 2026-12-02 PT: user explicitly asked to send the inquiry they had reviewed.
- Verified the maintainer's contact in the official iVim terms, then sent the
  source/dependency request by Gmail. Gmail returned the Sent label successfully.
- Message states installed version 2.55, iOS 27.2.1, overlap with Apple and Sun Keys
  keyboards, and persistence with `-u NONE`. No attachments or private documents.
- No reply received as of this update. No GitHub issue/comment was posted. Do not
  duplicate the request. App implementation remains paused at the source decision.

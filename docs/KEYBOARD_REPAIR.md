# iVim keyboard overlap repair

**Paused at the source-version gate.** Read [SOURCE_STATUS.md](SOURCE_STATUS.md)
and HANDOFF.md before implementing this plan. The public 2.15 fork builds, but no
matching source for the affected 2.55 app has been located. The plan below is
conditional, not authorization to silently replace 2.55 with an older fork.

## Objective and status

Keep Vim's command line, status line, and active cursor visible above the keyboard on the user's iPhone, including when switching between Apple's keyboard and Sun Keys. Preserve the user's existing Vim configuration, mappings, and text-file workflow.

This is an implementation handoff for any developer or coding assistant. It does not depend on a particular assistant provider. The geometry investigation below is based on upstream commit `d09cbb5f47e9088bbbcc32bb2f43834f4a0cf880`. No keyboard fix has been implemented or verified by this document. A build of the unmodified baseline is the first gate.

The user's report is that iVim's command line is obscured by the keyboard after a phone upgrade. Do not treat this as a proven defect in Sun Keys or as a confirmed root cause in the public iVim source. Upstream's README warns that public source may differ from the App Store version.

Confirmed by the user on 2026-12-02 PT: installed iVim **2.55**, iOS **27.2.1**;
the command line is covered with **both Apple's built-in keyboard and Sun Keys**.
The fork's public source identifies itself as 2.15. This version gap must be
considered when interpreting any reproduction or a successful build.

## Scope and protection of existing work

- Use a separately named app with a distinct bundle identifier and app-group identifier. Do not replace the App Store iVim installation or reuse its storage identity.
- Begin with synthetic text and a copied `.vimrc`. Do not modify or move the user's recovered original documents or configuration.
- Preserve normal, Insert, Visual, and operator-pending mappings, including FiveWay/Sun Keys private-use character mappings. Do not redesign keyboard behavior as part of this repair.
- Do not make an editor-core upgrade, document-storage migration, autosave redesign, or unrelated cleanup part of the initial fix.
- Layout logging must contain geometry and event state only. No document content, filenames, file paths, clipboard contents, typed keys, account identifiers, or full `.vimrc` contents belong in CI artifacts.
- A GitHub build passing does not prove the reported device problem is fixed. A real-device acceptance run is required.

## Confirmed resize flow

| Location | Current behavior |
| --- | --- |
| `iVim/VimViewController.swift`, `registerNotifications()` | Observes both keyboard-will-change-frame and keyboard-did-change-frame notifications. |
| Same file, `tuneFrameAccordingToKeyboard(_:)` | Reads the ending keyboard frame, derives an `isSplited` condition from window height and keyboard position, converts the keyboard rectangle with `window.convert(frame, to: v)`, then directly changes the root view's height. |
| Same file, `resetKeyboard()` and `click(_:)` | Suppresses frame tuning while resigning and regaining first responder; tapping the editor can invoke this path. |
| `iVim/VimViewController+ExtendedKeyboard.swift`, `inputAccessoryView` | Supplies either iVim's extended keyboard bar or an empty view. |
| `iVim/VimMainView.swift`, `addShellView(_:)` and `safeAreaInsetsDidChange()` | Constrains the editor to root-view edges at priority 750 and adjusts constants for safe-area insets. |
| `iVim/VimView.swift`, `layoutSubviews()` and `resizeShell()` | Sends the editor frame dimensions to `gui_resize_shell`, which allows Vim to recalculate its layout. |

There are therefore two responsibilities to verify independently: UIKit must allocate the correct visible editor rectangle, and Vim must receive the resulting dimensions and place its command line within that rectangle.

## Hypotheses to test

These are plausible failure modes, not established causes:

1. **Coordinate-space mismatch.** The notification frame is compared with window geometry and converted as though it already belongs to the window. Nonzero window origins, rotation, or scene geometry may expose a mismatch.
2. **Root-view ownership conflict.** UIKit may relayout the controller's root view after its height has been manually changed, leaving the editor behind the keyboard.
3. **Misclassification by `isSplited`.** The heuristic can select full window height for a frame that still occludes the editor.
4. **Stale geometry after keyboard reset.** A frame change during the `shouldTuneFrame == false` interval may be ignored and not reconciled afterward.
5. **Insets or accessory accounting.** The safe-area bottom inset, keyboard occupied area, and iVim accessory bar may be applied inconsistently. Double subtraction produces excess empty space; missing subtraction produces overlap.
6. **Vim resize propagation.** Even with correct UIKit geometry, a missed or stale shell resize could leave the command line on an obsolete row.

## Work sequence

### Gate 1: build the baseline

Build the checked-out source before editing keyboard handling. Record the commit, Xcode version, SDK, simulator runtime, scheme, configuration, and build result. Keep compatibility/build repairs separate from the layout patch. If the source does not build, identify that blocker first; do not call an unbuilt geometry patch a fix.

### Gate 2: reproduce and measure

Record the exact iPhone model, iOS build, installed iVim version, Sun Keys version, orientation, keyboard-height setting, and iVim accessory-bar setting. Start with a synthetic document and clean config, then repeat with a copy of the user's original config. Record whether the stock keyboard, Sun Keys, or both trigger the problem.

Add opt-in, debug-only geometry instrumentation. Emit a sequence number and elapsed time for each relevant event, plus:

- root-view bounds and editor bounds;
- window bounds and screen-to-window coordinate conversion results;
- keyboard end frame, keyboard layout-guide frame, and their intersection with the app;
- safe-area insets, accessory-bar visibility and height;
- first-responder state, `shouldTuneFrame`, orientation, and foreground state;
- Vim rows/columns, character cell size, and command/status/cursor rectangles where available;
- actual dimensions sent to `gui_resize_shell`.

Collect at keyboard will/did change, view layout, safe-area change, foreground return, and keyboard-reset entry/exit. Avoid logging every draw. Coalesce unchanged snapshots. Provide a debug UI-test access point for the same numeric state so screenshots are supporting evidence rather than the sole test oracle.

### Gate 3: implement a bounded layout repair

For iOS 15 and newer, evaluate using `UIKeyboardLayoutGuide` to position the editor bottom while keeping the root view full screen. Keep the editor's top and side edges within its safe area. Establish one rule for the bottom edge; do not leave the existing manual root-height mutation active on the same path.

Apple's default guide behavior tracks a docked keyboard and uses the bottom safe area when the keyboard is absent. Verify accessory-bar treatment on the actual iOS runtime rather than subtracting an assumed extra height. Use automatic constraint updates for keyboard-height changes and rotation. Confirm that the resulting editor layout still reaches `gui_resize_shell`.

If supporting pre-iOS-15 devices remains a requirement, retain a separate, explicit fallback. Convert notification coordinates from the correct screen coordinate space, measure actual overlap against the stable root bounds, clamp dimensions, and change an editor constraint rather than resizing the root view. Reconcile geometry after suppressed notifications. Do not add fixed device-specific offsets or fixed keyboard heights.

Treat iPad floating and split keyboards as a separate compatibility case: do not silently shrink the whole editor to a floating keyboard's top edge. Decide and document whether `followsUndockedKeyboard` is required before enabling it. The immediate release target is the reported iPhone problem.

### Gate 4: regressions and phone acceptance

Follow `ACCEPTANCE_TESTS.md`. Preserve diagnostics from a failing baseline and the same successful scenarios after the change. Run simulator tests in GitHub Actions; run Apple's keyboard and the user's actual Sun Keys build on the physical iPhone. A separately signed test build can be delivered only after a successful build and an explicit distribution setup.

### Gate 5: controlled adoption

After phone acceptance, use copies of representative notes and the original Vim configuration for a short editing trial. Verify save/reopen behavior and independent export before considering daily use. Keep the source commit and build artifact for the accepted version. The existing installation and recovered originals remain available throughout this process.

## Evidence and references

- [Upstream source and build caveat](https://github.com/terrychou/iVim/tree/d09cbb5f47e9088bbbcc32bb2f43834f4a0cf880)
- [Keyboard handling](https://github.com/terrychou/iVim/blob/d09cbb5f47e9088bbbcc32bb2f43834f4a0cf880/iVim/VimViewController.swift)
- [Editor constraints](https://github.com/terrychou/iVim/blob/d09cbb5f47e9088bbbcc32bb2f43834f4a0cf880/iVim/VimMainView.swift)
- [Vim resize bridge](https://github.com/terrychou/iVim/blob/d09cbb5f47e9088bbbcc32bb2f43834f4a0cf880/iVim/VimView.swift)
- [Apple: adjusting layout with the keyboard layout guide](https://developer.apple.com/documentation/uikit/adjusting-your-layout-with-keyboard-layout-guide)
- Historical related reports: [command-line position #73](https://github.com/terrychou/iVim/issues/73), [incorrect window height #254](https://github.com/terrychou/iVim/issues/254), [tap causes keyboard animation #278](https://github.com/terrychou/iVim/issues/278), [screen stretching #260](https://github.com/terrychou/iVim/issues/260). These reports establish related symptoms, not the cause of this user's incident.

# Keyboard repair acceptance tests

## Status and prerequisites

This is a test specification, not a record of tests already passed. Build the unmodified baseline first. Keep build compatibility repairs and the keyboard layout change in separate commits. See `KEYBOARD_REPAIR.md` for the observed resize flow and unconfirmed hypotheses.

Use the separately identified test app and synthetic files. Keep the original App Store iVim, recovered notes, and original `.vimrc` intact. Use a copied configuration for compatibility tests; do not edit mappings to make the layout tests pass.

Record for every result:

- source commit and test-app build number;
- Xcode/SDK and simulator runtime, or physical device model/iOS build;
- Apple keyboard or Sun Keys version, keyboard height, and orientation;
- clean configuration versus copied original `.vimrc`;
- iVim accessory-bar setting and relevant display/font settings;
- scenario, pass/fail/blocked, geometry trace, and synthetic-content screenshot if useful.

## Automated geometry contract

Expose measured geometry through a debug-only test interface. Use one common coordinate space for comparisons. Do not infer success solely from a screenshot or from the constraints that the implementation intended to activate.

Let `R` be the root bounds, `E` the rendered editor rectangle, `K` the keyboard's actual occupied rectangle, and `A` the accessory rectangle when it is reported separately. Let `S` be the root safe-area rectangle. Use the highest top edge of the actual bottom-docked keyboard/accessory occlusion as `O_top`; do not count an accessory twice if already included in `K`. Set the measurement tolerance to `epsilon = 1 / displayScale` points (one physical pixel).

After each transition settles:

1. **No overlap:** for a bottom-docked keyboard, `E.maxY <= O_top + epsilon`.
2. **No excess bottom gap:** `abs(E.maxY - min(S.maxY, O_top)) <= epsilon`, unless a separately documented intentional editor margin exists. Account for Vim's cell rounding inside `E`, not by accepting an arbitrary gap in UIKit geometry.
3. **Keyboard absent:** `abs(E.maxY - S.maxY) <= epsilon`.
4. **Stable root:** showing/hiding the keyboard must not resize `R`; only the editor's allocated area changes. Rotation or window-size changes may resize `R`.
5. **Containment:** `E` has positive dimensions and remains inside the root's allowed horizontal/top safe area within `epsilon`.
6. **Vim resize propagation:** the dimensions passed to `gui_resize_shell` match the final editor dimensions under the implementation's documented pixel/point rounding. Validate Vim's effective rendered bounds, not just that the call occurred.
7. **Visible Vim UI:** the command-line rectangle (both rows with `cmdheight=2`), status line, and visible cursor are contained in `E` and do not intersect keyboard/accessory occlusion. Obtain these from Vim/rendering diagnostics when possible; otherwise label this assertion manual rather than claiming automated coverage.
8. **Stable completion:** wait for the relevant animation/layout completion and unchanged geometry across three consecutive layout snapshots, with a bounded timeout such as five seconds. Fail on timeouts, invalid geometry, or unsatisfiable-constraint warnings. Do not hide intermittent failures with an unbounded retry loop.

### Numeric fixture cases

These dimensions are synthetic test inputs, not claimed device specifications. Verify the intended layout policy through observable frames. Unit tests of a geometry helper, if one is introduced, supplement integration tests rather than replacing them.

| Case | Synthetic input | Required result |
| --- | --- | --- |
| Docked portrait | Root height 844, bottom safe inset 34, keyboard top 544 | Editor bottom at 544; root remains 844 high. |
| Keyboard grows | Same root; top changes from 544 to 474 | Editor bottom follows to 474 without an extra safe-area subtraction. |
| Keyboard hides | Root height 844, bottom safe inset 34, no overlap | Editor bottom at 810. |
| Offset window | Screen-space window origin y=100; keyboard top y=650 | Convert to local y=550 before computing overlap; do not use 650 as editor height. |
| Offscreen keyboard | Keyboard rectangle has no intersection with root | Use the bottom safe area, without negative/oversized dimensions. |
| Landscape | Change root size and safe-area edges while keyboard is visible | Recompute from actual new geometry; no cached portrait height. |
| Accessory included | Keyboard frame already contains accessory area | Reserve the occupied area once. |
| Accessory separate | Accessory sits directly above keyboard frame | Editor bottom is at the accessory's top. |
| Repeated notifications | Will/did-change and equal-frame notifications repeat | Final geometry remains identical; no cumulative shrinking. |
| Reset suppression | Frame changes around resign/become first responder | Final layout reconciles with the current keyboard, regardless of event ordering. |

## GitHub Actions coverage

- [ ] Baseline build succeeds, with toolchain and runtime recorded.
- [ ] Test-app identity is distinct from the original app.
- [ ] Simulator tests run with the onscreen keyboard enabled; an attached simulated hardware keyboard must not accidentally suppress the test subject.
- [ ] All supported fixture geometry cases pass.
- [ ] UI tests exercise keyboard presentation/dismissal, orientation changes, and app foreground return.
- [ ] Test diagnostics establish editor and Vim layout behavior; screenshots use synthetic text only.
- [ ] Failed tests preserve logs, screenshots, and `.xcresult` artifacts when available; successful tests retain a compact result summary.
- [ ] Release/signing credentials are not available to untrusted pull-request jobs.

GitHub runners automate builds and simulator tests. Do not report the physical-device Sun Keys checks below as passed because a simulator test passed. Do not assume that UI automation can provision, enable, or reliably exercise a third-party keyboard without a separate validated setup.

## Physical iPhone checklist

Run each geometry scenario with Apple's keyboard and Sun Keys. Repeat the essential workflow with a clean config and the user's copied original config. If the failure appears only with one configuration, preserve the distinction rather than changing the original to hide it.

| Scenario | Pass condition |
| --- | --- |
| Cold launch | Editor appears at the correct height and command line is visible after keyboard presentation. |
| Normal to Insert to Normal | Cursor, status, and command line remain visible; `jk` and the user's Escape mapping work as before. |
| Enter Ex command | `:`, command text, and result/error messages remain visible with `cmdheight=2`. |
| Apple ↔ Sun Keys | Each keyboard change settles to its actual height; no command-line overlap or stale blank gap. |
| Sun Keys height/preset change | All supported portrait/landscape heights resize the editor correctly without modifying the keyboard app. |
| Rotation | Portrait → landscape → portrait succeeds while editing and while entering an Ex command. |
| Accessory bar | Showing/hiding iVim's extended bar reserves the correct space once. |
| Tap to position | Repeated taps do not leave a stretched editor or hidden command line after keyboard reset. |
| Background/foreground | Switch to another app and return repeatedly; editor size and input focus recover. |
| Hide/show keyboard | No stale bottom gap after hiding, and no overlap when showing again. |
| Dictation | Start/stop Apple's dictation, then return to Sun Keys and Vim editing without stale geometry. |
| Font/display variation | User's chosen font and relevant display scaling keep command/status rows visible. |

Perform at least ten consecutive keyboard-switch/rotation/foreground cycles on the reported device. Record any intermittent failure; do not describe a partially passing run as fixed. If the app supports iPad or external keyboards, run separate compatibility checks for hidden, floating, split, and hardware-keyboard states before claiming those configurations are supported by the repair.

## Preserve the editing workflow

- [ ] Load a copy of the user's original `.vimrc` without rewriting its settings or abbreviations.
- [ ] Verify the comma leader, `jk`, `:ll`, `:vrc`, `:s`, `:f`, `:bn`, and `:bp` against their original definitions. Resolve any copied fixture paths inside the test container explicitly and document that setup; do not silently rewrite the source configuration.
- [ ] Verify Sun Keys/FiveWay private-use mappings in Normal, Insert, Visual, and operator-pending modes, including Escape on the command line.
- [ ] Open/switch buffers and use netrw with synthetic files.
- [ ] Save a synthetic UTF-8 file containing representative Unicode, reopen it, and compare exact contents/bytes with the expected fixture.
- [ ] Exercise undo/redo, clipboard paste, search, and date insertion without changing their behavior.
- [ ] For move/rename mappings, use disposable fixtures only and verify results; those commands must never run on the user's originals during testing.
- [ ] Export a test document independently of the app and read it back.
- [ ] Open the original iVim installation separately and confirm the test app has not replaced it or altered its configuration/documents.

## Release gate and handoff

Mark the repair accepted only when the baseline is documented, the failing scenario is reproduced or its diagnostic evidence is captured, the same scenario passes after the patch, automated regressions pass, and the user confirms the physical-phone workflow. If a scenario cannot be reproduced or tested, record it as unresolved; do not substitute a guessed root cause or a passing build.

The handoff should contain the accepted commit, build/signing method, test result table, remaining limits, and a simple rollback route to the untouched original installation. No app-data migration or deletion is part of this acceptance procedure.

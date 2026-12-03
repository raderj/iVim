# Source-version decision

Checked 2026-12-02 PT. Keyboard implementation is paused while this is resolved.

## What is established

- The user runs iVim **2.55** on iOS **27.2.1**, with command-line overlap using
  both Apple's keyboard and Sun Keys.
- The user reports that the overlap persists with launch arguments `-u NONE`.
  Their vimrc is unlikely to be the sole cause. No direct device test was done.
- The public source cloned from `terrychou/iVim` has marketing version **2.15**
  in its Xcode project and default-branch commit
  `d09cbb5f47e9088bbbcc32bb2f43834f4a0cf880` dated 2020-12-30.
- `git ls-remote --heads --tags https://github.com/terrychou/iVim.git` returned
  master, v8, v81 and tag v1.0. There is no public 2.55 tag in those results.
- The official releases endpoint returned only v1.0, a 2020 dependency release
  with Frameworks.tar.gz and Resources.tar.gz, not a newer application source drop.
- The official README warns that public source may lag the App Store version.
- [Issue #281, GitHub Lags App Store](https://github.com/terrychou/iVim/issues/281)
  was opened 2024-07-19 asking where source matching App Store 2.55 can be found.
  It is open with zero comments when checked. This is another user's report,
  not an explanation or promise from the maintainer.
- A review of the author's public repositories found no newer complete iVim
  application source. Related component repositories are not a substitute.

Conclusion: **no public source corresponding to 2.55 was located**. This is not
proof that the source cannot be obtained, or evidence of a maintainer's motives.
The gap from 2.15 to 2.55 does not establish exactly forty builds. It does make
feature parity and the relevance of the old keyboard implementation uncertain.

## What the version gap contains

The version number alone overstates precision. The public project's 2.15 version
field dates to commit `6b13ed53c2d77e010dda2bff66e7e449b9fd486c` (2020-02-26).
The default branch includes later code, through the Ctrl-to-Esc merge
`fe7a03e485da96544c747e9fbf87a32235f171be` (2020-05-14). Its final 2020-12-30 commit
changes only README.md. We cannot equate the snapshot to an exact App Store build.
The bundled Vim core identifies as 8.1, with patch 2110 at the top of version.c.

Selected later App Store release notes provide a feature map, not source patches:

| Versions | Documented changes |
| --- | --- |
| 2.27-2.29 | Reworked external documents, sharing and empty-file handling. |
| 2.29-2.31 | Multiple windows, graphical file browser, Shortcuts and Markdown preview. |
| 2.40 | Native version control through iVim Pro. |
| 2.41-2.43, 2.51 | Keyboard behavior fixes, including alerts obscured by the keyboard. |
| 2.45-2.47 | New font interface, finer sizes and display fixes. |
| 2.53-2.54 | Shell aliases, sequences, session changes and crash fixes. |
| 2.55 | Preview themes and web preview window. |

Source: https://apps.apple.com/us/app/ivim/id1266544660 (Version History).
These notes do not identify the cause of the currently reported overlap.

Static inspection found a single AppDelegate-owned UIWindow and manual keyboard
frame resizing, without UIKit scene lifecycle integration, in the public snapshot.
No implementation of the later preview or native version-control UI was located.
The README advertises iplug, but searching app/Vim sources did not find its command
implementation. README feature claims therefore cannot establish code parity.
These are inspection findings, not runtime checks or proof of every missing feature.

For this user's plain-text workflow, external-file reliability and keyboard/layout
behavior are the most consequential uncertainties. Some later optional interfaces
may be dispensable, but that does not remove the need to test opening, saving,
reopening, netrw and custom keymaps in an isolated test app. No decision to resume
older-source implementation has been made. An exact changed-file or line-count
comparison requires the missing source corresponding to 2.55.

## Completed work and its limits

The fork https://github.com/raderj/iVim now compiles as an unsigned arm64 iOS app
using Xcode 16.4 and the iOS 18.5 SDK. Successful run:
https://github.com/raderj/iVim/actions/runs/47048876084 .

Changes comprise reproducible dependencies, shared scheme, framework paths,
two narrow C/Objective-C compiler compatibility corrections and documentation.
No keyboard handler was changed. Nothing was signed, installed, or substituted
for the user's app. The build does not establish runtime behavior on iOS 27.2.1
or compatibility with the user's documents/configuration.

## Next decision

Prefer obtaining a branch/archive corresponding to 2.55 from the maintainer.
If unavailable, an older fork is a separate maintenance project: assess missing
features and runtime regressions explicitly before the user chooses that path.
Do not frame it as simply patching the app already installed on the phone.

Maintainer inquiry sent by email on 2026-12-02 PT with explicit user authorization.
Gmail confirmed the message in Sent. Recipient was the contact published in the
maintainer's [official terms](https://github.com/terrychou/docs/blob/master/ivim-terms-of-use.md).
No reply received as of this update. No other maintainer message was posted.
App implementation remains paused pending the source-version decision.

Subject: iVim 2.55 source request — keyboard overlap on iOS 27.2.1

Sent inquiry (greeting and signature omitted):

> Is source corresponding to App Store iVim 2.55 available, including the matching
> dependency/build instructions? The public Xcode project identifies itself as
> 2.15. We are investigating keyboard overlap on iOS 27.2.1 with both Apple's
> keyboard and a third-party keyboard (Sun Keys), also reported with `-u NONE`, and would
> like to fix the matching version.

## References

- https://github.com/terrychou/iVim
- https://github.com/terrychou/iVim/blob/d09cbb5f47e9088bbbcc32bb2f43834f4a0cf880/iVim.xcodeproj/project.pbxproj
- https://github.com/terrychou/iVim/releases/tag/v1.0
- https://github.com/terrychou/iVim/issues/281
- https://apps.apple.com/us/app/ivim/id1266544660

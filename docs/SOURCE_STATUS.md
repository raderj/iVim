# Source-version decision

Checked 2026-12-02 PT. Keyboard implementation is paused while this is resolved.

## What is established

- The user runs iVim **2.55** on iOS **27.2.1**, with command-line overlap using
  both Apple's keyboard and Sun Keys.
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

Possible maintainer inquiry (draft only; not sent):

> Is source corresponding to App Store iVim 2.55 available, including the matching
> dependency/build instructions? The public Xcode project identifies itself as
> 2.15. We are investigating keyboard overlap on iOS 27.2.1 with both Apple's
> keyboard and a third-party keyboard and would like to fix the matching version.

## References

- https://github.com/terrychou/iVim
- https://github.com/terrychou/iVim/blob/d09cbb5f47e9088bbbcc32bb2f43834f4a0cf880/iVim.xcodeproj/project.pbxproj
- https://github.com/terrychou/iVim/releases/tag/v1.0
- https://github.com/terrychou/iVim/issues/281
- https://apps.apple.com/us/app/ivim/id1266544660

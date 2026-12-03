# iVim dependency audit

For current setup, use the scripts in [BUILD.md](BUILD.md). This document records
the original upstream audit. Its manual extraction/path-normalization suggestions
below have already been implemented by the fork's bootstrap and project changes;
do not repeat them or bypass the bootstrap's completion checks.

Audited upstream commit `d09cbb5f47e9088bbbcc32bb2f43834f4a0cf880` (2020-12-30). This is a build-feasibility record, not confirmation of a working app or Simulator build.

## Confirmed acquisition route

The missing frameworks are **not missing from all upstream distribution**: the author publishes two assets in [release v1.0](https://github.com/terrychou/iVim/releases/tag/v1.0), dated 2020-04-26. In [issue 109](https://github.com/terrychou/iVim/issues/109), the author directs builders to these assets; the reporter subsequently confirms a successful build in 2020. The release says to place extracted `Frameworks` and `Resources` beside `iVim.xcodeproj`.

Both assets were downloaded and their archive contents and Mach-O headers inspected during this audit. Checksums below identify the observed bytes; upstream release metadata does not supply independent digests.

| Asset | Bytes | Observed SHA-256 |
| --- | ---: | --- |
| `Frameworks.tar.gz` | 28,571,798 | `9aca7e1c75a6212fa0391bbac24a7db5d10ab3f6d2fcf70c8ac76dd5c7dcff65` |
| `Resources.tar.gz` | 16,423,415 | `8eab7cc85177df59dc71da58d07d35125e360f09bf8d7cf150b84798fe9dbb1b` |

## Project references and archive contents

Evidence is `iVim.xcodeproj/project.pbxproj`: PBXFileReference, Embed Frameworks, Resources, and framework/header search settings. All the non-SDK frameworks below are absent from the Git checkout itself.

| Project framework references | Release asset status |
| --- | --- |
| `ios_system`, `files`, `shell`, `text`, `tar`, `awk`, `bc_ios` | Present under `Frameworks/` |
| `curl_ios`, `ssh_cmd`, `libssh2`, `openssl`, `network_ios` | Present under `Frameworks/` |
| `python3_ios`, `pythonA`, `pythonB`, `lua_ios` | Present under `Frameworks/` |
| `freetype`, `harfbuzz`, `openblas` | Present under `Frameworks/` |
| `ivish`, `catimg_ios`, `text_cmds_ios` | Present under `Frameworks/`, but project references use `../frameworks/`; normalize these paths before building |
| `catimg` | Referenced in project navigator but absent from asset; no build-phase use found for this reference, unlike `catimg_ios` |
| `file_ios`, `less_ios` | Extra frameworks in asset; keep until dynamic command dependencies are audited |
| `Accelerate`, `StoreKit` | System SDK frameworks, not downloaded assets |

The Resources archive contains `python/` (including Python 3.7 runtime), `commandDictionary.plist`, `extraCommandsDictionary.plist`, and `commandPersonalities.plist`. Command dictionaries must stay compatible with framework exports; do not upgrade arbitrary individual binaries just to make the compiler pass.

## Architecture blocker

All 24 framework binaries in the release are device binaries. Twenty-three contain ARMv7 and ARM64 slices; `openblas` contains ARM64 only. The inspected ARM64 slices use `LC_VERSION_MIN_IPHONEOS`. None contains an x86 Simulator slice or a distinct ARM64 Simulator platform slice.

Consequently:

- An unsigned **device build** is the first feasible full-app compilation probe using these assets, subject to current compiler/linker compatibility.
- These archives cannot directly supply the full app's Simulator dependencies. ARM64 device code is not ARM64 Simulator code.
- Run isolated geometry tests without these frameworks while establishing the device build. Label them explicitly as geometry tests, not full-app UI coverage.
- Full Simulator UI tests need compatible Simulator builds of the dependency set, or a separately identified reduced test target. A reduced target does not establish production feature parity.

## Candidate source routes, not validated replacements

- [holzschu/ios_system](https://github.com/holzschu/ios_system): upstream source/build instructions and newer XCFramework releases. README describes `swift run --package-path xcfs build` and core targets. Match ABI/API and command dictionary expectations before substitution.
- [holzschu/python3_ios](https://github.com/holzschu/python3_ios): historical Python 3.7 port with Simulator build scripts; README now marks it obsolete and points to newer CPython work. Replacing this with current Python is a separate migration, not a keyboard fix.
- [holzschu/network_ios](https://github.com/holzschu/network_ios): network command source and XCFramework build route.
- Exact source revisions/build recipes for the release's `ivish`, split Python frameworks, and all auxiliary dependencies have not been established. Do not claim reproducibility from source until resolved.

## Modern-toolchain and distribution checks

The project targets iOS 10, uses Swift 5 settings, stores the scheme under `xcuserdata/terry`, and contains the original developer's bundle/team/App Group settings. Existing unit/UI test files are empty templates. Current Xcode build and launch are unverified.

Before installation, use the repair app's own main/share bundle IDs, App Group, and iCloud containers. Keep downloaded binaries out of Git. Retain their notices and review component-specific licenses before distributing: the root README permits modification subject to Vim copyright, but that does not license every binary under a single blanket term. `vim/runtime/doc/uganda.txt`, `ctags58/COPYING`, bundled component notices, and framework source provenance need review.

## Next commands on macOS / GitHub Actions

After fetching and verifying both archives and inspecting extraction paths, extract them into a temporary directory; then copy `Frameworks` and `Resources` into the project root. Normalize the three embedded sibling-directory references first. With a shared scheme and a deployment target supported by the selected Xcode, probe compilation with:

```sh
xcodebuild -version
xcodebuild -list -project iVim.xcodeproj
xcrun lipo -info Frameworks/ios_system.framework/ios_system
xcrun vtool -show-build Frameworks/ios_system.framework/ios_system
xcodebuild -project iVim.xcodeproj -scheme iVim \
  -configuration Debug -destination 'generic/platform=iOS' \
  ARCHS=arm64 CODE_SIGNING_ALLOWED=NO \
  IPHONEOS_DEPLOYMENT_TARGET=15.0 build
```

The deployment target above is a proposed build probe, not a statement about the minimum version ultimately supported. Record exact Xcode version, SDK, first compiler/linker failure, and full log. Do not produce an installable or signed release from a failing or partially stubbed build.

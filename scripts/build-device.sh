#!/bin/bash
# Compile-only feasibility probe. No signing, installation, or upload to Apple.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p build
run_stamp="$(date -u +%Y%m%dT%H%M%SZ)-$$"
result_bundle="build/device-build-${run_stamp}.xcresult"
xcodebuild -version | tee build/xcode-version.txt
xcodebuild -project iVim.xcodeproj -scheme iVim \
  -configuration Debug -destination 'generic/platform=iOS' \
  -derivedDataPath build/DerivedData -resultBundlePath "$result_bundle" \
  CODE_SIGNING_ALLOWED=NO CODE_SIGNING_REQUIRED=NO CODE_SIGN_IDENTITY='' \
  DEVELOPMENT_TEAM='' IPHONEOS_DEPLOYMENT_TARGET=15.0 \
  ARCHS=arm64 ONLY_ACTIVE_ARCH=YES \
  build 2>&1 | tee build/device-build.log

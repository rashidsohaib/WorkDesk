#!/usr/bin/env bash
# Build backend/target/x86_64-pc-windows-gnullvm/release/workdesk-chrome.exe from Linux.   Usage: tools/windows/build-backend.sh [check]
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); cd "$HERE/../../backend"
export RUSTC_BOOTSTRAP=1
export CARGO_TARGET_X86_64_PC_WINDOWS_GNULLVM_LINKER="$HERE/zcc" CC_x86_64_pc_windows_gnullvm="$HERE/zcc" AR_x86_64_pc_windows_gnullvm="$HERE/zar"
cargo ${1:-build} --release -Zbuild-std=std,panic_abort --target x86_64-pc-windows-gnullvm

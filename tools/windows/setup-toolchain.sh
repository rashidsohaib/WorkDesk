#!/usr/bin/env bash
# One-time setup of a Linux machine for cross-compiling the Windows backend (no Windows, no rustup target download needed):
#   * zig (pip) is the C compiler/linker,
#   * the Rust standard library for Windows is compiled from source (-Zbuild-std), so rust-src of the SAME Rust version is needed.
set -euo pipefail
pip install --quiet ziglang
V=$(rustc --version | cut -d' ' -f2)
SR=$(rustc --print sysroot)/lib/rustlib/src/rust
if [ ! -d "$SR/library/core" ]; then
  T=$(mktemp -d); git clone --depth 1 --filter=blob:none --sparse --branch "$V" https://github.com/rust-lang/rust "$T/rust"
  (cd "$T/rust" && git sparse-checkout set library && git submodule update --init --depth 1 library/backtrace)
  mkdir -p "$SR" && cp -r "$T/rust/library" "$T/rust/Cargo.lock" "$SR/"
fi
echo "toolchain ready (rust $V)"

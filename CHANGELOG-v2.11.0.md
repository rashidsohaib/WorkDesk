# WorkDesk v2.11.0 — Windows support

* **New: Windows 10 / 11 (64-bit) as a portable .exe** (`WorkDesk-Chrome-v2.11.0-x64-portable.exe`, no installer) built from the **same source tree** as the Linux AppImage.
* The mail engine is platform-neutral now: data folders (`%LOCALAPPDATA%` / `%APPDATA%` on Windows, XDG on Linux), the vault key (Windows MachineGuid instead of `/etc/machine-id`), secure random numbers, the scheduled-mail sender (detached background process on Windows), opening links with the default browser.
* Linux behaviour is unchanged (same files, same vault key, same tests: `tests/drive.py` all PASS).
* Build scripts for the Windows version under `tools/windows/` (cross-built from Linux).
* Tests now find their helper files relative to the script (they no longer need `/home/claude/wd/tests`).

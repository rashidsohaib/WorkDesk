# WorkDesk v2.11.7
- **Spell check fixed at its root.** Reproduced in a real Electron: when the dictionary is already on disk (every launch after the first) Chromium reports it "initialized" but the open page keeps checking against nothing, and re-requesting the same language does nothing. WorkDesk now clears the language list and sets it again at start-up (and 4 s later) — exactly what switching Spell Check off/on did.
- Dictionaries are now bundled (en-US, en-GB; Australian uses the British dictionary), so the first run needs no internet.

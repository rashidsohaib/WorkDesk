# WorkDesk v2.11.6
- Reply / Reply all / Forward now keep inline (embedded) images in the quoted message (the cid: pictures are converted before quoting; they are re-attached as inline images on send).
- Spell check start-up: the language is re-requested when Chromium reports the dictionary ready (download finished/initialised) and at 1.5 s, 5 s and 15 s after launch; the page re-applies spell check at 2.5, 6, 12 and 25 s and whenever the dictionary becomes ready. Spell events are written to the log (workdesk-chrome.log) for diagnosis.

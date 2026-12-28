# WorkDesk v2.11.1

1. **Background mail download.** The backend now checks the Inbox itself (every "Check for mail every N minutes", Settings) even when WorkDesk is minimized or idle — it no longer depends on the window timer, and checks immediately after the computer wakes from sleep. New messages are downloaded (headers and bodies) so they open instantly, and the list refreshes by itself when you return.
2. **Faster loading.** Server connections are kept warm for 25 minutes (was 4) with a keep-alive ping, so opening a message no longer pays for a fresh Gmail login after a pause.
3. **Toolbar order.** Settings → "Toolbar buttons": move each button of the message-list toolbar and of the conversation toolbar up/down; "Restore default order" resets.
4. **Active hyperlinks.** Links in plain-text emails (http/https, www., e-mail addresses) are now clickable. Click opens the in-app web tab; Ctrl/⌘-click opens the system browser.
5. **Avatars.** The row checkbox is replaced by a coloured initial circle; click it to select (checkmark). The header select-all still works.
Multiple accounts follow in v2.12.0.

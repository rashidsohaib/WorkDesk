# WorkDesk Chrome v2.10.10

* **Fixed: Reply / Reply all / Forward of a message you sent from WorkDesk.** The quoted copy of your earlier message lost its own signature (and anything in it) and was overwritten by the *Send As* signature of the new reply; the new message itself ended up with no signature of its own. The quoted message now stays exactly as it was and the signature is added once, above the quote.
* Test: `tests/reply_sig.py`.

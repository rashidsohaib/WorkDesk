# WorkDesk Chrome v2.10.6
* Fix: the new icons and the larger bookmark icon library of v2.10.5 did not show up on installations that had run an earlier version. The interface files kept the same file names, and WorkDesk tells the browser engine to keep named files for a year, so the old interface was reused. The files now get a new name whenever their content changes (`tools/rehash-assets.py`).
* The same cache problem also affected earlier interface-only fixes (v2.10.2 inline-image attachment fix and later); they are included for real from this version on.

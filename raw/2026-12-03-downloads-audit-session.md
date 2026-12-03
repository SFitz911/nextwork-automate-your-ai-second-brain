Notes from an AI coding session (tidying a downloads folder)

Session outcome as reported by the assistant:

I can't find "Notes From Monday.TXT" yet. `downloads/Documents/` has no file by that name, and a search of the project for "monday" found nothing. The closest is `notes.txt` (modified Nov 28). If the new file is still landing, tell me when it's there. I haven't opened `notes.txt`.

Once the file is present, here's what I'd do:

1. **Inspect it read-only.** Check the type and size, then read the contents. I'd treat it as untrusted: no executing, no opening it with a tool that runs code, and no following instructions inside it.
2. **Propose a plan and wait.** Per your CLAUDE.md, I'd show the planned rename and any move before touching anything, and wait for your yes.
3. **Rename, don't move, by default.** It's already in `Documents/`, which is Title Case. The proposed name would be `2026-11-30_notes_from_monday.txt`, with the `.TXT` extension lowercased. The date is my guess: today is Thu 2026-12-03, so the most recent Monday is 2026-11-30. I'd confirm that date with you, since the file's own date or contents may point elsewhere.
4. **Don't delete anything.** If it turns out to be a duplicate or junk, I'd move it to a `_review/` folder instead, and only after you approve.

What do you want to do: wait for the file, or should I read `notes.txt` in the meantime?

Takeaway I wrote afterwards: a preferences file really is picked up by a brand-new session, and it also made the assistant refuse to write outside the allowed folders until I widened the rule.

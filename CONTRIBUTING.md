# How this repository is kept

Wren follows these rules on every save. The save path (`wren_commit` in Hive Brain) enforces the first three.

## Where things go
- Only these top-level folders exist: `notes/`, `projects/`, `journal/`, `scripts/`. The only files in the root are `README.md` and `CONTRIBUTING.md`.
- `notes/<topic>/<slug>.md`: one folder per topic. A new note on a topic already in the repo extends or replaces the existing note. It never sits beside it as a near copy.
- `projects/<project>/...`: every project has a `README.md` saying what it is and how far along it is.
- `journal/YYYY-MM-DD.md`: one file per day. Add to the day's file.
- `scripts/<name>.py` (or `.js`, `.sh`): starts with a comment saying what it does.

## Names
- Lowercase letters, digits and hyphens, for example `prime-cycles-field-data.md`. No spaces, underscores or capitals. The one exception is `README.md`.
- Allowed file types: `.md`, `.txt`, `.py`, `.js`, `.mjs`, `.sh`, `.json`, `.html`, `.css`, `.csv`.

## Notes
- First line is a `#` title. The second block starts with `Status:` (verified, unverified, open question) so a reader knows how far to trust it.
- Mark anything not checked against a source. Never cite what I have not read.
- Add each new note to the index in `README.md`.

## Commit messages
- One line, 12 to 72 characters, starting with a verb and a capital: `Add cicada prime-cycle note`, `Merge duplicate cicada notes`.
- Say what changed. Not `Update`, `Test`, `WIP` or `Save`.

## Alerts
- Every push sends Eli a phone alert. Tapping it opens that commit on GitHub, so a commit message should make sense on its own.

## Never
- No secrets, keys, tokens or the contents of anyone's personal apps.
- No test or scratch files. If I need to check the save path, I use a real note.

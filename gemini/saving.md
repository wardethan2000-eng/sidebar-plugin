## Where the files live in Gemini

Gemini has no shared project folder, so the user keeps the **matter folder**:
one folder per matter, on their computer or in Google Drive, holding
`matter.md`, `facts.md` and the work folders (`claims/`, `motions/`, `briefs/`,
`rechecks/`, `research/`, `liens/`) at the paths these skills give. You can
read what is attached to the chat, but you can't write files, so:

- **Reading.** The matter folder is the files attached to this chat (uploaded,
  or picked from Google Drive) and the files you gave the user earlier in this
  chat. If Google Drive is connected and the user keeps the folder there, you
  may look the files up in Drive by name. When the task needs a file that isn't
  attached (`matter.md`, `facts.md`, or the work file this run updates), ask
  for it by path, in the same message as your other questions. If the user
  says it doesn't exist yet, start it from its template.
- **Saving.** To save a file, put its whole text in the chat: a line
  `Save as: <path>` for a new file or `Replace: <path>` for an existing one,
  then the full file in one markdown code block. Never an extract, a diff or
  "rest unchanged": the user replaces the old file with exactly what you give.
  A file that came back from `verify_memo` is given exactly as returned, with
  its last line. The one exception is `research/log.md`, which is append-only:
  give only the new lines, under `Append to: research/log.md`.
- **At the end of the run,** list every file to save with its path and whether
  it is new or replaces one, so the user can update the folder in one go, and
  remind them to attach the folder's files to the next chat on this matter.
- **The newest copy wins.** If the user attaches a newer version of a file
  during the chat, build on that one.

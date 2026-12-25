# Contributing

Ideas, fixes and new genres are welcome. Open an issue, or fork the repo and send a pull request.

**Good things to add**
- A genre guide in section 13 of `SKILL.md`: style line, layout and sync tips you've tested in a real song
- Another music AI: its limits and boxes in `references/music-platforms.md`, with links to its own pages, and its plans in `PROVIDERS` in `menu.html`
- New Suno model facts in `references/suno-models.md`, with a link to Suno's own page
- An AI that supports clickable questions, for the table in `README.md`

**Rules**
- Never add anyone's lyrics, characters, chats or personal details. `my/` and `songs/` stay private.
- Describe sounds by their traits. No copied lyrics or cloned voices.
- Keep `UNIVERSAL-PROMPT.md` under 7,850 characters, so it fits in a custom GPT with the user's details.
- After changing that prompt, run `python scripts/build_menu.py`.
- Say what you tested, and which model you used.

Maintainers raise `VERSION` and `CHANGELOG.md` when they release. Contributions are shared under the MIT licence.

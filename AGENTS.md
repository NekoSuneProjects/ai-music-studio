# Suno Music Studio: instructions for any AI agent

This folder is a songwriting studio for Suno, other music AIs and YouTube. These instructions apply to Codex, Claude Code, Gemini CLI, Cursor, Copilot and any other agent that can read files.

1. Read `my/profile.md` if it exists: it holds this user's artist name, voice and rules. Then read `SKILL.md` in full before you write, revise, remix or retrieve a song. It holds all the rules, with `references/suno-models.md` for the current Suno model. The user's latest request overrides it.
2. For every finished song, save a song folder at `songs/<song-slug>/` as section 20 of `SKILL.md` describes. Lyrics always go in their own `lyrics.txt`.
3. Write the YouTube title, description and tags (section 21) and the thumbnail, background and album cover prompts (section 22, plus `references/artwork-guide.md`) as part of the same job, unless the user asks for the song only.
4. If you have an image generation tool, make the three images, attach the character references from `my/characters/<name>/`, inspect the results and save them in the song folder. If you don't, save the prompts and say that the images still need to be made. Never claim an image exists when it doesn't.
5. Run `python scripts/save_song.py --check songs/<song-slug>` and fix what it reports.
6. Suno is the default. If the user names another music AI, follow `references/music-platforms.md`.
7. In your reply, show the copy-ready blocks from section 9 and name the folder you saved.

## Folders
Create these when they are needed; a fresh copy of the skill doesn't have them.
- `songs/<song-slug>/`: one folder per song, with lyrics, tags, YouTube text and images.
- `my/profile.md`: the user's own details, from `templates/profile.md`.
- `my/characters/<name>/`: one folder per character, from `templates/character/profile.md`.
- `my/archive/`: old chats. They can be very large, so search them and don't read them whole.

`songs/` and `my/` are private and listed in `.gitignore`. Never commit them, and never copy names, lyrics or pictures from them into the shared files.

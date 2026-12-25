# AI Music Studio

Write songs with any AI (Claude, Codex, ChatGPT, Gemini, Grok and others) for any music AI, including Suno, Udio, ElevenMusic, Mureka and models on your own PC. Each song gets its own folder with separate files for the lyrics, style tags, YouTube text, thumbnail and album cover prompts.

## Pick your AI

| AI | What to do |
|---|---|
| **Codex, Claude Code, Gemini CLI, Cursor and other agents** | Open this folder and ask for a song. The agent reads `AGENTS.md` (Claude through `CLAUDE.md`, Gemini through `GEMINI.md`), follows `SKILL.md` and saves the song folder. If an agent doesn't pick that up, say "Read AGENTS.md first". |
| **ChatGPT, Claude.ai, Gemini, Grok and other chats** | Paste all of `UNIVERSAL-PROMPT.md` as the first message, or into the instructions of a project or custom GPT. Fill in "My details" at the top. Then ask for a song. For the full genre playbooks, also upload `SKILL.md`. |

Example: `Romantic Frenchcore about a first kiss in Paris, female vocal, 3 minutes`

## Use the menu

**Clickable menu:** open `menu.html` in your browser. Choose your AI, start from an idea, a feeling or your own lyrics, then pick the style, what to leave out and the cover art. Press the button, and paste into the chat that opens. ChatGPT and Claude don't let a web page fill the chat in reliably, so the paste is up to you.

**Inside a chat:** once the AI has the prompt, type `menu`.

**Which AIs show clickable buttons in the chat?** It depends on the app and mode. The skill uses buttons when the AI has them and a numbered list when it doesn't, so it works everywhere.

| AI | In the chat |
|---|---|
| Claude, Claude Code | Clickable choices |
| ChatGPT | Clickable choices in some chats, otherwise the numbered list |
| Gemini CLI | Clickable choices |
| Codex, Cursor | Clickable choices in Plan mode; other modes vary |
| Gemini app, Grok and others | Numbered list, or use `menu.html` |

Checked December 2026. `menu.html` gives everyone the same buttons.

**One-tap menu in ChatGPT:** make a custom GPT, or a project, with `UNIVERSAL-PROMPT.md` as its instructions. In a custom GPT, add `Menu` as a conversation starter and turn on web search and image generation. Then tick "This chat already has the song rules" in `menu.html` for a much shorter paste.

If you edit `UNIVERSAL-PROMPT.md`, run `python scripts/build_menu.py` to update the menu.

## Updates

Before the first song in a session, the AI checks GitHub for a newer version. If there is one, it shows what changed and asks:

- **Yes:** updates now. Your `my/` and `songs/` folders are never touched.
- **Later:** asks again in a week, or whenever you say.
- **Never:** stays on your version. Say "update my prompts" or "update my chat" when you want the newest one.

Agents use `scripts/update.py` for this, and `menu.html` asks with buttons. A chat AI can only check if it can open web pages, and it only remembers "later" or "never" for that chat unless it has memory. Updating a chat doesn't change a prompt you saved in a project or custom GPT, so paste the new one there.

If you downloaded a ZIP, the files an update replaces are kept in `my/backups/`. If you use git and have changed the files yourself, the update stops instead of overwriting your work.

## Make it yours (optional)

It works straight away. To have the AI remember you:

1. Copy `templates/profile.md` to `my/profile.md` and fill in your artist name, custom voice and favourite sounds.
2. Add your characters for artwork. Attach a picture and say "Add this as a character called My Character", or follow `references/characters-guide.md`.

```
my/                          private, never uploaded
  profile.md
  characters/my-character/   profile.md and reference.jpg
  archive/                   old chats you want to search
songs/                       private, never uploaded
```

These folders aren't in a fresh download. The AI and the save script create them when needed.

## Pick your music AI

Choose it in `menu.html`, or tell the AI: `Make this for Udio`. You can also paste a link to any other music site.

| | Free plan | Downloads on Free | Selling Free songs |
|---|---|---|---|
| **Suno** (default) | 50 credits a day | No | No |
| **ElevenMusic** | 25 songs a day | 5 a day | Yes, with a credit; streaming release needs Pro |
| **Google Flow Music** | Daily credits | Unlimited | Not clearly stated |
| **Udio** | 10 credits a day | No, not on paid plans either | No downloads |
| **Mureka** | 4 songs a day | No | No |
| **LumiMusic** | 4 songs in total | No | No, unless you pay later |
| **Treblo** | Unlimited | Yes | Yes |
| **Soundverse** | About 3 songs in total | MP3 | No |
| **Tad AI** | Up to 2 songs | Check the site | No |
| **MusicAI** | 2 songs a month | No | No, unless you pay later |
| **Canva** | Up to 10 tracks a day | Only inside a Canva design | No |
| **Constants** | About 3 songs a month | Check the site | Not stated |
| **MusicGPT** | 10+ songs a month | Check the site | No |
| **ACE-Step** | Unlimited, on your own PC | Yes | Yes, but check the song is original |

The menu also has Musicful, instrumental tools (Stable Audio, AIVA, SOUNDRAW), video and design tools (Freebeat, FlexClip) and models you can run on your own PC (ACE-Step, HeartMuLa, YuE2, DiffRhythm 2).

Checked December 2026. Paid plans, prices and sources are in `references/music-platforms.md`. Limits change often, so trust the site if it says something different.

### Suno

**Tell it your Suno plan:** Free, Pro, Premier or Platinum. The AI asks once and `menu.html` remembers it. Free has no Exclude box, Max Mode, Weirdness, Style Influence, Personalize or custom voice, so those are left out and the style text does more of the work.

The newest Suno model is the default on paid plans, and v6-mini on Free (v6.1 when last checked). Suno updates often, so its version details are in one file, `references/suno-models.md`, and an AI with web search checks for newer models. For a site with one text box, paste `music-prompt.txt` from the song folder, which has the style and lyrics in one prompt.

**Who owns the song?** On Suno Free, Suno owns it, you can't download it, and it's for personal, non-commercial use only. On Pro or higher, you own it and can release it, within your monthly downloads: 20 on Pro, 60 on Premier, 120 on Platinum. Upgrading later doesn't cover songs you made on Free. Details and Suno's own links are in `references/suno-models.md`.

## Save a song from a chat AI

Chat AIs can't write to your PC, so they reply with one bundle. Copy it, then run:

```
python scripts/save_song.py --clipboard
```

This splits the bundle into files and points out common problems. You can also save the reply as a text file and run `python scripts/save_song.py reply.txt`. An existing song is never overwritten; the new one is saved as `-v2`.

## What's in a song folder

```
songs/kiss-me-in-paris/
  title.txt
  style.txt                 Style of Music
  exclude.txt               Exclude Styles
  settings.txt              settings for Suno or your music AI
  lyrics.txt                lyrics only, ready to paste
  music-prompt.txt          style and lyrics in one prompt, for any music AI
  youtube-title.txt
  youtube-description.txt
  youtube-tags.txt
  thumbnail-prompt.txt      thumbnail with title text
  background-prompt.txt     video background without text
  cover-prompt.txt          square album cover with title and artist
  video-prompt.txt          only if you ask for an AI video
  song.json                 artist, music AI, genre, BPM, mood and version
  thumbnail.jpg             added once generated
  background.jpg            added once generated
  cover.jpg                 added once generated
```

Check a folder at any time with `python scripts/save_song.py --check songs/kiss-me-in-paris`.

## Make the thumbnail, background and album cover

- **An agent with image generation:** ask "Make the thumbnail, background and album cover for songs/kiss-me-in-paris".
- **Any other image AI:** paste in the prompt file and attach your character's picture from `my/characters/`.

The default look is in `references/artwork-guide.md`. Edit that file to change it for every AI.

A song written with one AI can have its images made by another, because the prompts are saved in the folder. Then crop each download to the right size (needs `pip install pillow`):

```
python scripts/fit_image.py download.png songs/kiss-me-in-paris/thumbnail.jpg
python scripts/fit_image.py download.png songs/kiss-me-in-paris/background.jpg --size 1920x1080
python scripts/fit_image.py download.png songs/kiss-me-in-paris/cover.jpg --size 3000x3000
```

Check the spelling on every image before you upload it, because image AIs often get text wrong.

## Install as a skill (optional)

To use this from any folder, copy it to `~/.agents/skills/ai-music-studio/` for Codex or `~/.claude/skills/ai-music-studio/` for Claude Code, keeping `SKILL.md` at the top of that folder. Then ask: "Use the ai-music-studio skill to write a song".

## Search your old chats

Import a chat export (PDF, TXT or Markdown), then ask for a song by name:

```
python scripts/import_archive.py my-chat.pdf --output my/archive/my-chat.txt
```

PDFs need `pip install pymupdf`.

## Share it on GitHub

`.gitignore` leaves out `my/`, `songs/`, PDFs and audio files, so your lyrics, characters and chats stay on your PC. Upload with git or GitHub Desktop:

```
git init
git add .
git status
```

Check the `git status` list before you commit. **Don't drag the folder onto the GitHub website**, because that ignores `.gitignore` and would upload your private files.

## Contribute

New genres, music AIs and fixes are welcome. See `CONTRIBUTING.md`. Free to use and change under the [MIT licence](LICENSE).

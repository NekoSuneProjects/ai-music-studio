# Using a song in any music AI

Suno is the default; its current model is in `suno-models.md`. Use another column only when the user names another tool. Checked December 2026; apps change often, so the fields and limits shown in the app win over this table.

| Tool | Where the style goes | Lyrics | What to exclude | Notes |
|---|---|---|---|---|
| **Suno** (default) | Style of Music | Lyrics box, tags as in `SKILL.md` | Exclude Styles | Settings in `SKILL.md` section 3 |
| **Udio** | Prompt box, as short comma-separated tags. Manual Mode uses exact tags only | Custom lyrics editor, with `[Verse]`, `[Chorus]`, `[Bridge]` | Use the exclusion option if the app shows one | Often builds a song in parts, so extend section by section |
| **ElevenLabs Music** | One natural-language prompt with genre, mood, key and BPM | In the prompt, or per section in a composition plan | Negative styles in a composition plan | Official maximum is 5 minutes |
| **Google Lyria / Gemini** | One prompt that names the main instruments and how the song builds | Same prompt, under a `Lyrics:` header with section tags | Negative prompt in the API; otherwise describe what you do want | Clip model makes 30 seconds; full-song models take a length such as "3-minute song" |
| **MiniMax Music** | Prompt, up to about 2000 characters | Lyrics field, up to about 3500 characters | No separate field confirmed | Use plain tags such as `[Verse]` and `[Chorus]` |
| **ACE-Step** (runs locally) | Caption: genre, instruments, mood, production | Lyrics field with `[verse]`, `[chorus]`, `[bridge]` | No separate field confirmed | Set BPM, key and duration in their own fields where offered |
| **Any other tool** | Style or prompt box | Lyrics box if there is one | Negative box if there is one | With only one box, paste `music-prompt.txt` |

## Converting a song
1. Keep the title, hook, lyrics, syllable budgets and BPM. Those rules help with any singing model.
2. Drop Suno-only items: Variety, Style Influence, Weirdness, Max Mode, Persona, the model name and any production cue lines the tool sings.
3. `[End]` is a Suno habit. Remove it elsewhere in case the model sings it; `music-prompt.txt` already does this.
4. Simplify tags if the tool ignores or sings them: `[Verse 1: rap]` becomes `[Verse]`, with "rap verses" in the style.
5. Put the tool's name and its settings in `settings.txt`, and set `platform` in `song.json`.
6. If you don't know a tool's fields or limits, say so and use `music-prompt.txt`. Don't invent settings.

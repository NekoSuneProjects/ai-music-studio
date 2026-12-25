# Current Suno models

**Last checked:** 25 December 2026. **Newest:** v6.1 and v6.1-wild, released 14 December 2026.

Suno changes models often. This is the only file with version details, so update it here and the rest of the skill follows.

| Model | Use it for | Plan |
|---|---|---|
| **v6.1** (default) | Precision: stays close to the prompt | Paid |
| **v6.1-wild** | Experiments and fringe genres: more varied melodies in every take | Paid |
| **v6**, **v6-wild** | A song that already worked on them; still in the model picker | Paid |
| **v6-mini** | Free accounts and quick drafts | Free |

## What each plan has
From Suno's plans page, December 2026. Prices are in pounds and change, so check [suno.com/pricing](https://suno.com/pricing).

| | Free | Pro | Premier | Platinum |
|---|---|---|---|---|
| **Price, paying monthly** | £0 | £8 | £22 | £90 |
| Yearly sale price, per month * | £0 | £6 | £18 | £75 |
| Models | v6-mini | v6.1, v6.1-wild, v6 family | same | same |
| Song credits | 50 a day | 2,500 a month | 10,000 a month | 15,000 a month |
| **Song downloads** | **None** | 20 a month | 60 a month | 120 a month |
| Commercial use rights | No | Yes | Yes | Yes |
| Exclude Styles, Max Mode, Weirdness, Style Influence, Personalize ** | No | Yes | Yes | Yes |
| Your own voice, custom models | No | Yes | Yes | Yes |
| Stem separation | No | 2 types | 3 types | 3 types |
| Suno Studio | No | No | Yes | Yes |
| Remix: extend, cover, change speed | Yes | Yes | Yes | Yes |
| Edit: crop, fade, replace or add a section | No | Yes | Yes | Yes |
| Add vocals or an instrumental to a song | No | Yes | Yes | Yes |
| Inspire, Magic Song Descriptions | No | Yes | Yes | Yes |
| Longest audio upload | 8 min | 30 min | 30 min | 30 min |
| Generations at once | 4, shared queue | 10, priority | 10, priority | 10, priority |
| Extra credits and downloads to buy | No | Yes | Yes | Yes |
| Visual credits for images and video | No | No | No | 20,000 a month |

\* Seen on sale in December 2026 and may have ended. Quote the monthly price unless the user asks about yearly.

\*\* Reported by people using the app; the plans page doesn't list these. If the user sees something different, believe their screen.

A normal generation costs 10 credits and makes two songs, so Free is about 10 songs a day. Max Mode costs more.

**Plan around downloads:** choose the best take before downloading. A 20-song pack uses a whole month of Pro downloads.

## Who owns the song
A summary of Suno's terms (effective 3 September 2026), not legal advice.

| | Free | Pro or higher |
|---|---|---|
| Who owns the song Suno makes | Suno | You |
| Spotify, DistroKid, YouTube monetising, selling | No: personal, non-commercial use only | Yes, if you download it through Suno within your plan's monthly limit (20, 60 or 120 songs) |
| After you change plan | Upgrading doesn't give you rights to older Free songs by default | You keep the rights if you cancel |

- What counts is the plan you had **when the song was made**. To release a song made on Free, make it again on a paid plan.
- Lyrics you wrote yourself stay yours on every plan.
- **Remixes made with other users' songs** through Suno's remix feature are shared, and are non-commercial on every plan.
- Suno doesn't promise that a song will get copyright protection, even on a paid plan.
- A custom voice may only be your own voice.
- Free has no downloads, and Suno's terms don't allow getting around that by recording or ripping the song. Share the Suno link instead.

Sources: [Suno terms](https://suno.com/terms), [who owns the music](https://help.suno.com/en/articles/2416769), [Free plan rights](https://help.suno.com/en/articles/9601601), [songs made before subscribing](https://help.suno.com/en/articles/2425729)

## What v6.1 does better (from Suno)
- Clearer vocals and instruments, and better pronunciation across languages
- Steadier quality to the end of longer songs
- Closer to long, detailed prompts and to cues in [brackets]
- Better duets: each voice comes in where it should
- Less bleed between stems
- Describe an edit in plain language and it changes only that part: "swap this line", "make the chorus half-time"

## How to write for v6.1
These are this skill's recommendations, not Suno's rules.
- **Style:** put the most important words first. Up to about 400 characters is fine when each detail helps. Contradictions still cause drift.
- **Production cues:** add at most one short line in brackets under a section tag, about 3-8 words, for something that must happen there:
  ```
  [Drop 2]
  [half-time, growling reese bass, silence before impact]
  ```
  Use cues on the 3-5 moments that matter, not on every section. Never put cues in ( ), because those can be sung.
- **Duets:** tag who sings, e.g. `[Verse 2: female]`, `[Chorus: duet]`. With a custom voice, still leave the lead's sections untagged.
- **Fix, don't restart:** if one part is wrong, ask Suno to edit only that part. Editing needs Pro or higher; on Free, fix the lyric or style and generate again.
- **Syllable budgets, clean text, `[End]`:** keep them. They are about singing, not the model.

On v6, v6-wild and v6-mini, use the shorter style and one-word tags from `SKILL.md`, without cue lines.

## When a newer model comes out
If you can search, and "Last checked" is over four weeks old or the user mentions a model that isn't here:
1. Read Suno's [release notes](https://suno.com/release-notes) and its help page for the new model. Trust those over blogs and videos.
2. Tell the user in a line or two what changed, and use the new facts for this song.
3. With file access, update this file: date, table, what's better and how to write for it.

If you can't check, say which model these settings were written for. Never invent a feature or a setting.
Compare models fairly: same lyrics, style and settings, two takes each, then keep the one that sounds better.

Sources: [v6.1 FAQ](https://help.suno.com/en/articles/15140993), [v6.1 announcement](https://suno.com/blog/v6-1-and-v6-1-wild-crisper-vocals-more-control-and-bigger-exploration), [v6 FAQ](https://help.suno.com/en/articles/13924481)

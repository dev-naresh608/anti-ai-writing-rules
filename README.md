# Anti-AI writing rules

A writing rulebook that makes Claude, ChatGPT, Gemini, Cursor and other AI tools write like a person. No em dashes, no arrows, no "delve", no "I hope this email finds you well", no lists of three by reflex, no one-sentence-per-line LinkedIn posts.

It works as a Claude Code skill (`/human-writing-rules`) and as a single Markdown file you can attach to any other AI.

## What's in it

- Hard bans on punctuation and symbols: zero em dashes, en dashes and arrows, plus limits on exclamation marks, ellipses, emoji and curly quotes
- Formatting rules for plain-text formats like email, WhatsApp and captions
- 239 banned words, each with a plain replacement, plus a watch list
- 672 banned phrases, grouped by type: openers, transitions, filler, email, cold outreach, LinkedIn, captions, jargon
- 38 structural patterns that give AI text away, with a fix for each
- What good human writing does instead, drawn from Orwell, Strunk, Paul Graham, GOV.UK and the Plain English Campaign
- Honesty rules: no invented numbers, quotes, clients or stories
- Voice rules for cold emails, follow-ups, LinkedIn, Instagram, Facebook, X, WhatsApp, website copy, proposals, blog articles and client updates
- Indian business English for global clients ("kindly do the needful", "revert back", "PFA" and 36 more)
- 13 before and after rewrites
- A 32-point check the AI runs silently before every reply
- 341 sources

## Install in Claude Code

### Option 1: as a plugin

In Claude Code, run:

```
/plugin marketplace add dev-naresh608/anti-ai-writing-rules
/plugin install human-writing-rules@anti-ai-writing-rules
```

Plugin skills get a prefix, so the command is `/human-writing-rules:human-writing-rules`. You'll rarely need to type it: Claude loads the skill on its own whenever you ask it to write something.

### Option 2: copy the skill folder

This gives you the short command `/human-writing-rules`.

macOS or Linux:

```bash
git clone https://github.com/dev-naresh608/anti-ai-writing-rules.git
mkdir -p ~/.claude/skills
cp -r anti-ai-writing-rules/skills/human-writing-rules ~/.claude/skills/
```

Windows (PowerShell):

```powershell
git clone https://github.com/dev-naresh608/anti-ai-writing-rules.git
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills" | Out-Null
Copy-Item -Recurse .\anti-ai-writing-rules\skills\human-writing-rules "$env:USERPROFILE\.claude\skills\"
```

If the skill doesn't show up when you type `/`, run `/reload-skills` or start a new session. To use it in one project only, copy the folder into that project's `.claude/skills/` folder instead.

## Use it

Type the command, then say what you need and give it the facts:

```
/human-writing-rules Write a cold email to the owner of a furniture store in Leeds. Their mobile checkout breaks at the delivery-date step. Our proof: we fixed the same bug for another store and their mobile orders went from 31 to 52 a week.
```

You can also skip the command and just ask Claude to write something. The skill's description tells Claude to load it for any writing task.

Give it real details. The rules forbid invented numbers, clients and stories, so anything you leave out comes back as a [placeholder] for you to fill in.

## Use it with other AI tools

`human-writing-rules.md` in this repo is the complete rulebook in one file.

- ChatGPT: create a Project, add the file, and put this in the project instructions: "Follow human-writing-rules.md silently for everything you write." For a one-off chat, attach the file.
- Claude.ai: add the file to a Project with the same instruction. Or zip the `skills/human-writing-rules` folder and upload it as a custom skill in Settings.
- Gemini: create a Gem, upload the file as knowledge and add the same instruction.
- Cursor: copy the file to `.cursor/rules/human-writing-rules.mdc` in your project and set it to always apply, or mention it with `@human-writing-rules.md`.

The full file is about 30,000 tokens, so attach it once at the start of a chat, not in every message.

## Make it yours

Section 1 has a "Writer context" block written for me: Naresh Chaudhary, a frontend developer at Aavishkruti Solutions in Ahmedabad. Replace it with your own name, company, readers and spelling preference, or the AI will write as me.

- If you copied the skill folder, edit `SKILL.md` in your copy.
- If you fork this repo, edit `human-writing-rules.md`, then rebuild the skill folder:

```
python scripts/build-skill.py
```

## How the repo is laid out

```
human-writing-rules.md          the full rulebook in one file, for any AI
skills/human-writing-rules/
  SKILL.md                      core rules Claude loads first
  references/                   word list, phrases, patterns, formats, examples, sources
.claude-plugin/                 plugin and marketplace files for Claude Code
scripts/build-skill.py          rebuilds the skill folder from the rulebook
```

`human-writing-rules.md` is the file to edit. The skill folder is generated from it, with `SKILL.md` kept short so Claude loads the core rules first and reads the long lists only when it needs them.

## Where the rules come from

Wikipedia's "Signs of AI writing" guide (WikiProject AI Cleanup), research on words that AI overuses (Kobak and colleagues, Liang and colleagues, Juzek and Ward, Reinhart and colleagues), documentation from AI detector makers (GPTZero, Pangram, Originality.ai, Turnitin, Copyleaks), open-source anti-slop projects on GitHub, plain-writing guides, and cold email data from Gong, Lavender, Hunter and others. Section 15 of the rulebook lists all 341 URLs.

## Contributing

Spotted an AI habit that isn't covered? Open an issue or a pull request with the word or phrase, an example, and where you saw it.

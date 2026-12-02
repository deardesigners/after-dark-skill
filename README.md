# After Dark skill

Rules, templates, logos, font, background script and motion engine for **After Dark**, the evening programme of Run by Nuns, Via Ezio 21, Rome. A skill for Claude Code.

## Install or update

Open Claude Code (the Code tab in the Claude app, not the chat) and paste:

```
Set up the After Dark skill:
1. If ~/.claude/skills/after-dark is a git clone, run git pull in it. Otherwise delete it if it exists and run:
   git clone https://github.com/deardesigners/after-dark-skill.git ~/.claude/skills/after-dark
2. Install the font ~/.claude/skills/after-dark/fonts/Instrument-Serif/InstrumentSerif-Regular.ttf into ~/Library/Fonts.
3. Read SKILL.md and everything in references/.
4. Check that Python 3 with Pillow, Node and Google Chrome are available; install what is missing.
5. Tell me when you are ready and give me one example of how to ask for a post.
```

Then start a new session (the skill loads when a session starts), attach a photo and ask, for example:
"After Dark post: Hot Drip, Saturday 5 December, from 19:00, by reservation."

## Inside

- `SKILL.md`: how the agent works
- `references/`: rules, templates, exact layouts from Figma (`layouts.json`), pictures and wireframes of every template, example and don't
- `assets/`: the short logo a.d. and the full lock-up, transparent PNG
- `fonts/`: Instrument Serif (SIL Open Font License)
- `scripts/ad_blur.py`: the After Dark background
- `motion/`: the animation engine

CoFo Gothic, the café's running-text face, is licensed separately and is not included.

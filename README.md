# AI Skill Map

Too many agent skills? Give your AI one default skill for each job.

## Use it (Claude Code, about 5 minutes)
1. Copy the `skill-map` folder into `~/.claude/skills/`.
2. See what you have: `python list_skills.py`
3. Ask your agent: "Read my skills and fill in the skill map. One default per job. Do not delete anything."
4. Check its picks and change what you disagree with.

`list_skills.py` only reads your skill files and prints their names and descriptions. It covers `~/.claude/skills`, not plugin skills.

Free to copy and change.

## A big skill library to pick from
[alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) by Alireza Rezvani (MIT license). It is not mine and I did not audit it. Install only the set you need, not everything.

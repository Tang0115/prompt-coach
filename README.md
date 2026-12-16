# prompt-coach

A Claude Code skill that teaches you to write better prompts for coding agents.

Paste a draft and it looks at your project, tells you in plain words what the agent would have to guess, and helps you fix it yourself. If you only want the finished prompt, say "just write it".

It remembers how you're doing, so it can spot a gap you keep repeating and pick practice that fits.

## Install

```bash
git clone https://github.com/Tang0115/prompt-coach.git ~/.claude/skills/prompt-coach
```

Start a new Claude Code session afterwards. For Codex, link it to the same copy:

```bash
mkdir -p ~/.agents/skills && ln -s ~/.claude/skills/prompt-coach ~/.agents/skills/prompt-coach
```

To update later:

```bash
git -C ~/.claude/skills/prompt-coach pull
```

## Use it

| You want to | Type |
|---|---|
| Get coached on a draft | `/prompt-coach the streak resets wrong, fix it` |
| Work on an idea | `/prompt-coach help me word this: add reminders` |
| Get the finished prompt | `/prompt-coach just write it: add reminders` |
| Practise | `/prompt-coach drill me` |
| See how you're doing | `/prompt-coach show my progress` |
| Get unstuck | `/prompt-coach my agent failed twice on the login bug, what should I tell it?` |

You can also just ask, "is this prompt any good?" Run it inside your project so it can use your real file names and commands. It only works on the prompt and doesn't carry out the task.

## What a session looks like

This is shortened from a test on a small sample app.

**First draft:** `the streak resets wrong, fix it`

> Not ready yet. "Wrong" leaves the agent to guess which bug you mean. The code uses UTC (the world's reference clock) and ignores the user's time zone. The streak also shows 0 until you tick today. Which did you see, and what should have happened instead?

**Third draft:**

```text
People in Tokyo see their streak reset at the wrong time, it should go by
their own midnight. Look at todayFor in src/streaks.js. Write a test that
fails first, then fix it. dont add new packages. Done when npm run verify
passes, paste the failing run and the passing run
```

> Send it. The habit to keep: say what you saw and what should happen instead.

## What it checks

Think of a prompt as a ticket for a courier. Anything you leave out, they have to guess.

| Part | Question |
|---|---|
| Goal | What will be true when it's finished? |
| Where to look | Which file should the agent start in? |
| Limits | What must not change, and what can wait? |
| Done | Which check says pass or fail? |
| Proof | What should the agent paste back? |

Small jobs don't need all five. If your prompt is already good enough, it says "Send it" and stops.

## Practice and progress

`drill me` makes up one bad prompt for you to fix, then compares yours with a strong version. Each drill is new, aimed at what you're weakest at, and gets harder as you improve. Run it inside a project and it uses your real files. Say "drill me from the course" for one of the 122 ready-made prompts instead.

```text
Prompt skills: 14 of 30

Goal           ██████░░░░  3/5  often right
Where to look  ██████░░░░  3/5  often right
Limits         ████░░░░░░  2/5  getting the idea
Done           ████░░░░░░  2/5  getting the idea
Proof          ██░░░░░░░░  1/5  just starting  <- work on this
Right approach ██████░░░░  3/5  often right
```

- **Levels are earned.** Only first tries raise them. Fixing a prompt after a hint is good practice, but it doesn't count as knowing it. Levels 4 and 5 need good work on different days.
- **Your progress stays on your computer,** in `~/.prompt-coach/progress.json`. It holds results, short task labels and notes, never your full prompts. Say "reset my progress" to start again.
- **It needs Python 3.** Without it, coaching still works but nothing is remembered.
- **The first time it saves,** your agent may ask for permission. Choose "don't ask again" if you're happy with it.

## What's inside

- `SKILL.md`: how the coach works.
- `scripts/progress.py`: saves your progress and works out the levels.
- `references/practice.md`: how drills run.
- `references/situations.md`: 12 common situations, such as a new project, a bug or a big code review, with prompts to adapt for each.
- `references/examples.md`: 122 before/after prompts, used as the standard for drills.

The situations and examples come from a course on agentic software engineering. Both files are generated from it, so edits made here are overwritten the next time they're rebuilt.

Practice mode and levels were inspired by Jane Street's [socratic-tutor](https://github.com/janestreet/agent_skills/tree/master/socratic-tutor).

## License

MIT. See `LICENSE`.

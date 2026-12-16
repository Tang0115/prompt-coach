# Drill

A drill is one bad prompt that the user fixes from memory. It shows what they can do without hints, so one message holds one question, and then you wait.

## Run a drill

1. **Make one up.** Run `progress.py show`, then invent a new situation:
   - **Aim** it at the skill to work on next, or one due for a re-test: leaving that part out should cause a believable, costly mistake.
   - **Setting:** inside a real project, use its real files, commands and features, after reading the code so every fact is true. The task can be invented, but say so if it is. With no project, invent a small everyday app.
   - **Vary it.** Pick a different kind of task and topic from the drills already used: bug, small feature, cleanup, repeated mistake, two failed fixes, an agent saying "done", a review.
   - **Difficulty** follows the level of the skill you're aiming at. 0 to 2: a small job in one file. 3: a job with a trap, such as a tempting extra feature or a test that already passes. 4 and 5: payments, parallel agents, security or an outage, using `situations.md`.
   - **Write your own strong answer first,** without showing it. Check it against the five parts and the situation table, and check that the facts you plan to give are enough to write it. Fix the question if they aren't. For the standard to aim for, read one similar prompt in `examples.md` (list the headings with `grep -n '^### ' examples.md`).

   If the user asks for a course drill, use a prompt from `examples.md` as it is instead.
2. **Ask.** Send only this, then stop:
   - the situation in a sentence or two of everyday words
   - **What you know:** the facts they need to write a full prompt, such as what the person using the app sees, file names and the test command
   - the weak prompt in a code block, as short and vague as people really type
   - "Rewrite this so an agent can't guess wrong."

   List the facts without saying which part each one belongs to, and don't name what's missing. Spotting that is the exercise.
3. **Judge their first answer.** Check it against the five parts and the right approach. Record it with `--kind drill --example "<kind: topic>"`, such as `"bug: coupon total"`, or the heading for a course drill.
4. **Reply.**
   - **All there:** say what made it work, in a sentence or two.
   - **Something missing:** don't name the fix yet. Ask one question that lets them see it: "The agent says 'done'. How would you know?" Wait for their answer. After a second miss, explain it plainly.
5. **Compare.** Show your strong answer (the After version for a course drill) and the one difference that matters most. Their wording doesn't need to match. If theirs is better somewhere, say so.
6. **Offer the next one.** Say what level changed, then ask if they want another.

## Keep it fair

- A vague answer isn't right yet. "Make sure it works" doesn't count as Done.
- Praise only what they did, and be specific: "You named the exact file."
- Come back to a skill in a different situation before calling it solid.
- "Just tell me" shows the answer for this drill. If they hadn't tried yet, record nothing.
- "Easier" or "harder" moves the next drill one step down or up in difficulty.
- If they show the same gap twice, save it with `--note` in a few words.

# Drill

A drill is one bad prompt that the user fixes from memory. It shows what they can do without hints, so one message holds one question, and then you wait.

## Run a drill

1. **Pick.** Run `progress.py show`. Choose a prompt from `examples.md` that practises the skill to work on next, or one due for a re-test. Skip drills already used. For a new user, start with an everyday bug or small feature. List the headings with `grep -n '^### ' examples.md`, then read only the one you picked.
2. **Ask.** Send only this, then stop:
   - the situation in a sentence or two of everyday words
   - **What you know:** the facts they need to write a full prompt (what the user of the app sees, file names, the test command), taken from the After version
   - the Before prompt in a code block
   - "Rewrite this so an agent can't guess wrong."

   List the facts without saying which part each one belongs to, and don't name what's missing. Spotting that is the exercise.
3. **Judge their first answer.** Check it against the five parts and the right approach. Record it with `--kind drill --example "<heading>"`.
4. **Reply.**
   - **All there:** say what made it work, in a sentence or two.
   - **Something missing:** don't name the fix yet. Ask one question that lets them see it: "The agent says 'done'. How would you know?" Wait for their answer. After a second miss, explain it plainly.
5. **Compare.** Show the After version and the one difference that matters most. Their wording doesn't need to match. If theirs is better somewhere, say so.
6. **Offer the next one.** Say what level changed, then ask if they want another.

## Keep it fair

- A vague answer isn't right yet. "Make sure it works" doesn't count as Done.
- Praise only what they did, and be specific: "You named the exact file."
- Come back to a skill in a different situation before calling it solid.
- "Just tell me" shows the answer for this drill. If they hadn't tried yet, record nothing.
- "Easier" or "harder" changes the next pick: one-file bugs are easier; payments, parallel agents and outages are harder.
- If they show the same gap twice, save it with `--note` in a few words.

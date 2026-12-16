# Situations

Find the situation, then read only that section. Each move has a prompt to adapt: swap every [bracket] for something real.

1. Starting a brand-new project
2. Adding a feature to your own code
3. Working in someone else's codebase
4. Something is broken
5. The agent is going in circles
6. Production is on fire
7. The agent says “done”
8. Reviewing agent code
9. Before you ship: security
10. Cleanup and speed
11. Big jobs: parallel agents and long runs
12. Risky code: money, retries, two things at once

## 1. Starting a brand-new project

You're here if: An empty folder; An idea or a client brief; No code yet.

1. **Talk first.** Let the agent interview you before anything is built. Ideas are cheap to change in words, expensive in code.

   ```text
   I want to build [idea] for [who]. Before any code, interview me one question at a time until you understand who it's for, what it must do and what it must not do.
   ```

2. **Write the spec.** One page: the goal, what “done” means (acceptance criteria) and what you are not building (non-goals).

   ```text
   Write SPEC.md: the goal in one sentence, user stories, acceptance criteria I can test, non-goals, open questions. Then stop and wait for my review.
   ```

3. **Day-zero repo.** Make the repo ready for agents before any feature: a map, the checks, and one command that proves it all works.

   ```text
   Set up the repo before features: AGENTS.md (how to run, test, where things live), lint, type check and test commands, a pre-commit hook and CI that run them. Show each command passing.
   ```

4. **Walking skeleton.** The thinnest version that runs end to end. It proves every layer connects before you build features on top.

   ```text
   Build the thinnest version that runs end to end: [screen] → [API] → [database]. One real request, one test that proves it. No features yet.
   ```

5. **Plan, then slice.** Cut the spec into small slices. Each slice ends in something you can see or test.

   ```text
   Split SPEC.md into small slices in PLAN.md. For each: what changes and how we'll verify it. Build slice 1 only, then show me the proof.
   ```

Red flags:

- The agent starts coding before there is a spec
- “Set up everything” pulls in 20 packages on day one
- There's no single command that proves the app works

Done when:

- SPEC.md reviewed by you
- One command runs lint + types + tests, and CI runs it too
- The skeleton runs end to end
- PLAN.md lists the slices

Full examples in `examples.md`: “7.1 Day one: a brand-new project”; “7.1 Day zero: make the repo agent-ready”.

## 2. Adding a feature to your own code

You're here if: The app works and you know the code; You need new behaviour; The request is a sentence, not a spec.

1. **Pin the outcome.** Turn the request into a checklist you can test, plus what's out of scope. Unclear details get asked, not guessed.

   ```text
   Before coding [feature], write acceptance criteria as a checklist and list what's out of scope. Ask me about anything unclear.
   ```

2. **Name the shape.** Decide the data and where the change lives before writing logic. Ask for the smallest change.

   ```text
   Propose the data shapes and the files that will change. Keep it to the smallest change that meets the criteria. No code yet.
   ```

3. **Tests first.** Write tests from the checklist and watch them fail. A test that never failed proves nothing.

   ```text
   Write failing tests for each acceptance criterion. Run them and show me they fail for the right reason.
   ```

4. **Build in slices.** Make the tests pass one slice at a time, with the checks running after each.

   ```text
   Implement until the tests pass, one slice per commit. Run lint, types and the full suite after each commit.
   ```

5. **Prove it for real.** Run the actual app and look at the feature, not just the tests.

   ```text
   Run the app and show me [feature] working: a screenshot or the real output, step by step.
   ```

Red flags:

- The diff touches far more files than you expected
- A new abstraction appears “for later”
- Tests were written after the code and only check the happy path

Done when:

- Every criterion is ticked, with evidence
- The full suite is green
- The diff is small enough to review in one sitting

Full examples in `examples.md`: “2.1 New feature, details not decided yet”; “6.1 Any feature: the whole line in one kickoff”.

## 3. Working in someone else's codebase

You're here if: A new job or a client repo; You didn't write it; Some code looks weird or pointless.

1. **Map before you move.** A read-only session. The output is a written map, saved in the repo so the next session starts smart.

   ```text
   Read-only: change nothing. Explore this repo and write notes: entry points, main modules, how data flows, how to run and test it, and anything surprising. Add the essentials to AGENTS.md.
   ```

2. **Find the area.** Narrow down exactly which files and functions your task touches.

   ```text
   For [task], list the files and functions involved and how data flows through them. Cite file:line for each.
   ```

3. **Ask why first.** Chesterton's fence: don't remove a fence until you know why it was built. Weird code is often load-bearing.

   ```text
   [file:line] looks pointless. Before touching it, use git log and git blame to find why it was added. Tell me what would break without it.
   ```

4. **Pin today's behaviour.** Characterization tests record what the code does now, odd cases included, so you'll notice if you change it.

   ```text
   Write tests that pin what [function] does today, including odd cases. They must pass on the current code before we change anything.
   ```

5. **Small steps at a seam.** A seam is a spot where you can change behaviour without editing everything around it. Change there, in small reversible commits.

   ```text
   Make the change at [seam] in small, reversible commits. The characterization tests must stay green after each one.
   ```

Red flags:

- The agent “cleans up” things unrelated to the task
- Code gets deleted that nobody understood
- A big rewrite is proposed on day one

Done when:

- Notes are written into the repo
- Old behaviour is pinned by tests
- The change is small, and nothing unrelated moved

Full examples in `examples.md`: “7.4 First day in an existing repo”; “7.4 Mid-project: code that looks pointless”.

## 4. Something is broken

You're here if: A bug report or a failing test; “It works on my machine”; Wrong numbers, freezes, crashes.

1. **Reproduce it.** Make it fail on demand before anyone guesses. Then shrink it to the smallest input that still fails.

   ```text
   Step 1 only: reproduce [bug]. Write a failing test or script, then shrink it to the smallest input that still fails. Don't change app code yet.
   ```

2. **List hypotheses.** Several possible causes, cheapest to test first. Each one is tested with evidence, not opinion.

   ```text
   List 3 hypotheses for the cause, cheapest to test first. Test each with evidence (a log line, the debugger, git bisect). Report the cause, the evidence and what you ruled out.
   ```

3. **Fix the cause.** Fix it where it first goes wrong, not where the symptom shows. Hiding it (an extra retry, a try/catch) is not a fix.

   ```text
   Fix the cause at the first place the system goes wrong, not where the symptom shows. Show the repro failing on the old code and passing on the new.
   ```

4. **Pin it.** Keep the repro as a regression test so this exact bug can never quietly come back.

   ```text
   Keep the repro as a regression test. Run the full suite and show me both outputs.
   ```

5. **Prove it where it broke.** Check on the same surface it was reported on: same device, browser or data.

   ```text
   Show it fixed where it was reported: [device / browser / account / data].
   ```

Red flags:

- A fix appears before a repro
- The “fix” adds retries, sleeps or try/catch around the problem
- “Should be fixed now” with no output

Done when:

- Failing-then-passing output, pasted
- A regression test is in the suite
- You can say the root cause in one sentence

Full examples in `examples.md`: “7.5 Mid-project: a vague bug report”; “7.5 Mid-project: before any fix”.

## 5. The agent is going in circles

You're here if: Two fixes have already failed; You've said the same thing twice; The agent keeps “almost” fixing it.

1. **Stop at two.** A third try in the same direction is the doom loop. Stop changing code.

   ```text
   Stop changing code. List every attempt so far, why each one failed, and what we have ruled out.
   ```

2. **Attack the premise.** If every fix failed the same way, the idea they all share is probably wrong. Test that idea directly.

   ```text
   What assumption do all the failed fixes share? Write it down and test it directly before any new fix.
   ```

3. **Fresh context.** A long, messy session makes the agent worse. Start clean with only what matters.

   ```text
   New session. Goal: [goal]. Repro: [test]. Already ruled out: [list]. Start by confirming the repro fails.
   ```

4. **Turn it into a check.** If you corrected the same mistake twice, a reminder won't hold. Make a machine catch it every time.

   ```text
   I've corrected [mistake] twice. Add a check that fails automatically when it happens (a type, a lint rule, a test or a hook). Not another line in AGENTS.md.
   ```

Red flags:

- The context is very long and the agent repeats itself
- It apologises, then tries the same thing again
- You're approving diffs you no longer understand

Done when:

- You know why the earlier fixes failed
- The real cause is found with evidence
- The repeated mistake now fails a check

Full examples in `examples.md`: “7.5 Mid-project: stuck after two tries”; “2.4 Mid-project: the same mistake, twice”.

## 6. Production is on fire

You're here if: Users report an outage; Alerts or an error spike; A deploy just went out.

1. **Stop the bleeding.** Restore service first: roll back, or switch off the feature flag. Understand it later.

   ```text
   Production is failing since [time]. First: what changed (deploys, flags, config)? Recommend the fastest safe way to restore service. Don't deploy anything without my yes.
   ```

2. **Gather evidence.** Logs, metrics and traces from the window when it broke. Who is affected, and how many?

   ```text
   Read the logs and metrics from [time window]. What is failing, for whom, and since when? Quote the evidence.
   ```

3. **Debug on a copy.** Now run chapter 4 on a safe copy, never live on production.

   ```text
   Reproduce the failure locally or in staging with [data], then follow the bug steps: hypotheses, evidence, root cause.
   ```

4. **Blameless retro.** Write what happened and why, without blame. End with one structural check that stops a repeat.

   ```text
   Write a blameless retro: timeline, root cause, why our checks missed it, and one structural check (test, alert or gate) that would have caught it.
   ```

Red flags:

- Debugging live while users are still affected
- A hotfix ships with no test
- The retro ends with “be more careful”

Done when:

- Service restored first
- Root cause found with evidence
- A new check or alert is in place

Full examples in `examples.md`: “6.2 Mid-project: production is on fire”; “6.3 Mid-project: the Friday retro”.

## 7. The agent says “done”

You're here if: “Done!”; “All tests pass”; “Should work now”.

1. **Ask for proof.** Claims aren't evidence. Ask for the command and its real output.

   ```text
   Show me the proof: the exact command you ran and its real output. Then run the feature and show the result.
   ```

2. **Test the tests.** Would the tests fail if the feature broke? Break it on purpose and see (that's the idea behind mutation testing).

   ```text
   Break [feature] on purpose and show me which tests fail. If none fail, the tests are not testing it.
   ```

3. **Drive the real app.** Give the agent eyes and hands: a browser or simulator, clicking through like a user.

   ```text
   Use the browser to go through [user flow] like a user. Screenshot each step and tell me what you saw.
   ```

4. **Try the edges.** Empty, huge, slow, offline, double-click, wrong user: where real bugs hide.

   ```text
   List edge cases for [feature] (empty, huge, slow network, offline, double submit, wrong user) and show what happens for each.
   ```

Red flags:

- No output pasted, only a summary
- Tests mock the very thing they test
- Only the happy path was tried

Done when:

- Real output seen with your own eyes
- Tests fail when the feature is broken
- The edge cases are tried

Full examples in `examples.md`: “3.1 Mid-project: the agent says it's done”; “3.3 Mid-project: “I added tests, all green””.

## 8. Reviewing agent code

You're here if: A pull request is waiting; A big diff just landed; You're about to approve.

1. **Read the intent.** Start from what the change claims to do, then check the code matches.

   ```text
   Summarise this PR: what it changes, why, and what's risky. List the files from most to least risky.
   ```

2. **Risky parts first.** Spend your attention where mistakes cost most: login and permissions, money, deleting data, concurrency, migrations, outside services.

   ```text
   For each risky file, explain what could go wrong and point me to the test that covers it.
   ```

3. **Proof, not prose.** For each risky part, a test or a run, not an explanation.

   ```text
   For [risky part], show me a run or test output that proves it works, including one failure case.
   ```

4. **Too big? Split it.** A diff you can't review in one sitting is a diff you won't really review.

   ```text
   This PR is too big to review well. Split it into smaller PRs that each pass CI on their own.
   ```

5. **Second opinion.** Let another model attack it. A problem only counts if it is proven by a run.

   ```text
   Review this diff as an adversary. Try to break it. Report only problems you can prove with a run.
   ```

Red flags:

- Tests didn't change but the behaviour did
- A new package, secret or broad permission slipped in
- Errors are caught and silently ignored

Done when:

- You can explain the change in two sentences
- Every risky part has proof
- The PR is small enough to review

Full examples in `examples.md`: “7.3 Mid-project: an agent's PR is waiting”; “7.3 Mid-project: a big diff lands”.

## 9. Before you ship: security

You're here if: A new endpoint or screen with user data; A new package; You're about to merge or deploy.

1. **Check who can see what.** Most agent-built leaks are missing ownership checks. Prove user B can't reach user A's data.

   ```text
   For [endpoint], write a test that proves user B cannot read or change user A's data.
   ```

2. **Secrets and logs.** No keys in code, config or logs.

   ```text
   Scan this diff for keys, tokens and passwords, and for logs that print them. Report file:line.
   ```

3. **Injection.** Anywhere user input reaches SQL, a shell or HTML is a door.

   ```text
   Check every place user input reaches SQL, a shell command or HTML in this diff. Show how each is escaped or parameterised.
   ```

4. **Packages.** Agents invent package names. Check each one exists, is the right one, and is maintained. Pin it.

   ```text
   For each new package: does it exist on the registry, is the name exactly right, is it maintained? Pin it in the lockfile and run the audit.
   ```

5. **Safe release.** Ship through the gate: CI, a staged rollout and a way back.

   ```text
   Prepare the release: CI green, behind a feature flag or staged rollout, with a tested rollback step.
   ```

Red flags:

- “All tests pass”, but no test checks permissions
- A package name you've never heard of
- One agent can read private data, read untrusted text and send data out (the lethal trifecta)

Done when:

- An authorization test exists
- No secrets in the diff or logs
- New packages are verified and pinned
- Rollback is ready

Full examples in `examples.md`: “7.6 Mid-project: a new endpoint”; “7.6 Mid-project: adding a dependency”.

## 10. Cleanup and speed

You're here if: It works but it's messy; It's slow; A risky change is coming.

1. **Pin behaviour.** Before any cleanup, tests that prove behaviour stays the same.

   ```text
   Before refactoring [area], make sure tests cover its current behaviour. Add any that are missing and show them passing.
   ```

2. **Delete first.** The best cleanup is often removing code. Smallest change that solves it.

   ```text
   Refactor [area] without changing behaviour. Prefer deleting code. One idea per commit. The same tests must pass before and after.
   ```

3. **Measure first.** For speed, measure before you change anything and find what actually limits it.

   ```text
   Measure [operation] before changing anything. Tell me what limits it and how you know.
   ```

4. **One change at a time.** Change, measure, keep only what helps (hill climbing).

   ```text
   Try one change at a time. Measure each against the baseline. Keep only what helps and show before/after numbers.
   ```

5. **Log what you can't fix.** Old mess you can't fix today gets written down, and new copies get blocked.

   ```text
   Log [mess] as tech debt: where, why, the cost. Add a lint rule so no new copies appear.
   ```

Red flags:

- Behaviour changed during a “pure” refactor
- Speed claims without numbers
- A rewrite where a deletion would do

Done when:

- The same tests pass before and after
- Before/after numbers for speed
- The diff got smaller, not bigger

Full examples in `examples.md`: “7.2 Mid-project: a cleanup”; “3.3 Mid-project: speeding up old code”.

## 11. Big jobs: parallel agents and long runs

You're here if: Too big for one session; Several parts could be built at once; You want it to run overnight.

1. **Break it down.** Split into tasks and their dependencies (a DAG). Find what can run at the same time.

   ```text
   Split [job] into tasks with dependencies. Mark which can run in parallel and the critical path.
   ```

2. **Contracts first.** Agree the shared types and interfaces first, so parallel work fits together.

   ```text
   Write the shared types and interfaces between [part A] and [part B] first. Each agent builds against them.
   ```

3. **Keep them apart.** One agent per task, each in its own git worktree. No two agents edit the same file.

   ```text
   Run one agent per task, each in its own git worktree and branch. No two agents touch the same file.
   ```

4. **Leave a trail.** A progress file lets a fresh session (or you, tomorrow) pick up exactly where it stopped.

   ```text
   Keep PROGRESS.md updated: done, next, blockers, decisions and evidence, so a fresh session can resume.
   ```

5. **Merge and verify.** Merge one at a time; run everything after each merge.

   ```text
   Merge the branches one at a time. Run the full suite after each merge and stop at the first failure.
   ```

Red flags:

- Two agents editing the same file
- No way to resume after a crash
- Nobody checks the merged result

Done when:

- Every task is merged and verified
- PROGRESS.md is current
- The full suite is green after the last merge

Full examples in `examples.md`: “5.1 Mid-project: running agents in parallel”; “4.3 Mid-project: a job bigger than one session”.

## 12. Risky code: money, retries, two things at once

You're here if: Payments, webhooks, outside services; Retries and timeouts; Two writes that must both happen, or work running at the same time.

1. **Assume it fails.** Every call to another service can time out, repeat, arrive late or half-finish.

   ```text
   List every way [call] can fail: timeout, duplicate, out of order, partial write. Say how we handle each.
   ```

2. **Safe to repeat.** Idempotent: doing it twice has the same effect as once. Use an idempotency key.

   ```text
   Make [operation] safe to run twice, using an idempotency key. Add a test that sends it twice.
   ```

3. **Retry with care.** Timeouts on every call, retries with growing waits (backoff), and a limit.

   ```text
   Add a timeout to [call] and retries with exponential backoff and jitter, capped at [n]. Test the give-up path.
   ```

4. **Both or neither.** Two writes that must both happen go in one transaction, or through an outbox.

   ```text
   [write A] and [write B] must both happen or neither. Use a transaction or the outbox pattern, and test a crash in between.
   ```

5. **Model it first.** For tricky timing between parallel actors, write a small model and let a checker try every ordering.

   ```text
   Write a small TLA+ spec of [protocol] and check it with TLC before we write the code.
   ```

Red flags:

- Money stored as floating-point
- Retries with no limit or no idempotency key
- “It can't happen at the same time”

Done when:

- Each failure mode has a handled path and a test
- Repeating an operation is safe
- Tricky timing is model-checked

Full examples in `examples.md`: “1.4 Mid-project: a flaky API”; “1.4 Mid-project: a feature with two writes”.

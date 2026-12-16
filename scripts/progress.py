#!/usr/bin/env python3
"""Remember how someone is doing at writing prompts.

  progress.py show [--json]
  progress.py add --kind first|drill|rewrite --task "short label" goal=pass done=miss ...
                  [--example "heading from examples.md"] [--note "habit to watch"]
  progress.py reset --yes

Skills: goal, where, limits, done, proof, approach. Results: pass or miss.

Levels (0 to 5) are worked out from the saved results, never set by hand:
  - first and drill are unaided tries. A pass adds one level, a miss removes one.
    A first pass starts at 2, a first miss at 1.
  - rewrite comes after hints, so it can only lift a skill from 0 to 1.
  - Level 4 needs passes on 2 different days, level 5 on 3.

Saved in ~/.prompt-coach/progress.json (set PROMPT_COACH_HOME to move it).
"""
import argparse, datetime, json, os, pathlib, sys, tempfile

SKILLS = {
    "goal": "Goal", "where": "Where to look", "limits": "Limits",
    "done": "Done", "proof": "Proof", "approach": "Right approach",
}
WORDS = ["not tried yet", "just starting", "getting the idea", "often right", "solid", "could teach it"]
REVIEW_AFTER = [None, None, 2, 4, 10, 30]  # days without an unaided try before a skill is due again

HOME = pathlib.Path(os.environ.get("PROMPT_COACH_HOME") or pathlib.Path.home() / ".prompt-coach")
FILE = HOME / "progress.json"


def today():
    fixed = os.environ.get("PROMPT_COACH_TODAY")
    return datetime.date.fromisoformat(fixed) if fixed else datetime.date.today()


def load():
    if not FILE.exists():
        return []
    try:
        log = json.loads(FILE.read_text(encoding="utf-8"))["log"]
        for e in log:
            datetime.date.fromisoformat(e["day"]), e["kind"], e["task"], e["results"].items()
        return log
    except (ValueError, KeyError, TypeError, AttributeError):
        sys.exit(f"The progress file is damaged, so nothing was changed: {FILE}\n"
                 "Fix it, or run `reset --yes` to set it aside and start again.")


def save(log):
    HOME.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=HOME, suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump({"version": 1, "log": log}, f, indent=1, ensure_ascii=False)
    os.replace(tmp, FILE)


def work_out(log):
    state = {s: {"level": 0, "last": None, "missed": False, "days": set()} for s in SKILLS}
    for e in log:
        for skill, result in e["results"].items():
            if skill not in state:
                continue
            s = state[skill]
            if e["kind"] == "rewrite":
                s["level"] = max(s["level"], 1)
                continue
            s["last"], s["missed"] = e["day"], result == "miss"
            if result == "pass":
                s["days"].add(e["day"])
                cap = {1: 3, 2: 4}.get(len(s["days"]), 5)
                s["level"] = max(s["level"], min(max(s["level"], 1) + 1, cap))
            else:
                s["level"] = max(1, s["level"] - 1)
    due = [k for k, s in state.items() if s["level"] >= 2
           and (today() - datetime.date.fromisoformat(s["last"])).days >= REVIEW_AFTER[s["level"]]]
    weak = [k for k in SKILLS if 0 < state[k]["level"] < 3]
    untried = [k for k in SKILLS if not state[k]["level"]]
    focus = min(weak or untried or SKILLS,
                key=lambda k: (state[k]["level"], not state[k]["missed"], k not in due))
    return state, due, focus


def show(as_json):
    log = load()
    state, due, focus = work_out(log)
    if as_json:
        print(json.dumps({"skills": {k: {"level": s["level"], "last": s["last"]} for k, s in state.items()},
                          "due": due, "focus": focus, "entries": len(log)}))
        return
    if not log:
        print("No progress yet. This is a new user.")
        return
    total = sum(s["level"] for s in state.values())
    print(f"Prompt skills: {total} of {5 * len(SKILLS)}\n")
    for k, name in SKILLS.items():
        lv = state[k]["level"]
        mark = "  <- work on this" if k == focus else "  (time to re-test)" if k in due else ""
        print(f"{name:<15}{'█' * lv * 2}{'░' * (5 - lv) * 2}  {lv}/5  {WORDS[lv]}{mark}")
    print(f"\nWork on next: {SKILLS[focus]}")
    if due:
        print("Re-test: " + ", ".join(SKILLS[k] for k in due))
    notes = [f"{e['day']} {e['note']}" for e in log if e.get("note")][-3:]
    if notes:
        print("Notes: " + "; ".join(notes))
    used = [e["example"] for e in log if e.get("example")][-20:]
    if used:
        print("Drills already used: " + "; ".join(dict.fromkeys(used)))
    last = log[-1]
    print(f"Last time: {last['day']}, {last['task']}")


def add(a):
    results = {}
    for pair in a.results:
        skill, _, result = pair.partition("=")
        if skill not in SKILLS or result not in ("pass", "miss"):
            sys.exit(f"Can't read '{pair}'. Use a skill ({', '.join(SKILLS)}) and pass or miss, like goal=pass.")
        results[skill] = result
    log = load()
    before = work_out(log)[0]
    entry = {"day": today().isoformat(), "kind": a.kind, "task": a.task[:80], "results": results}
    if a.example:
        entry["example"] = a.example[:120]
    if a.note:
        entry["note"] = a.note[:160]
    save(log + [entry])
    after = work_out(log + [entry])[0]
    for k in results:
        x, y = before[k]["level"], after[k]["level"]
        print(f"{SKILLS[k]}: {x}/5 to {y}/5" if x != y else f"{SKILLS[k]}: stays at {y}/5")


def reset(yes):
    if not yes:
        sys.exit("This clears all progress. Run `reset --yes` if the user is sure.")
    if FILE.exists():
        stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
        backup = HOME / f"progress-{stamp}.bak.json"
        FILE.rename(backup)
        print(f"Cleared. The old file is kept at {backup}")
    else:
        print("Nothing to clear.")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("show").add_argument("--json", action="store_true")
    q = sub.add_parser("add")
    q.add_argument("--kind", required=True, choices=["first", "drill", "rewrite"])
    q.add_argument("--task", required=True)
    q.add_argument("--example")
    q.add_argument("--note")
    q.add_argument("results", nargs="+", metavar="skill=pass|miss")
    sub.add_parser("reset").add_argument("--yes", action="store_true")
    a = p.parse_args()
    if a.cmd == "show":
        show(a.json)
    elif a.cmd == "add":
        add(a)
    else:
        reset(a.yes)


if __name__ == "__main__":
    main()

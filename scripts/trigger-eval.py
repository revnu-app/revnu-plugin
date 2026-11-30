#!/usr/bin/env python3
"""Which skill Claude Code fires for each prompt, for one or more copies of this plugin.

  python3 scripts/trigger-eval.py --arm main=/path/to/main-checkout --arm new=. --reps 2

Runs `claude -p` (Sonnet) in a throwaway SaaS repo with only the given plugin loaded,
no hooks and no MCP servers, and records the first Skill call. Auth comes from your
user settings' apiKeyHelper/env when set, otherwise your normal login.
"""
import argparse, collections, concurrent.futures as cf, json, os, subprocess, tempfile
from pathlib import Path

PROMPTS = [
    ("growth", "how do we get more customers for this?", {"revnu"}),
    ("growth", "we need more clinics signing up this month. what should we do? start on it", {"revnu"}),
    ("growth", "help me grow revenue for shiftline", {"revnu"}),
    ("growth", "follow up with the clinics from last week's demo calls and keep the pipeline moving", {"revnu"}),
    ("growth", "plan our launch for the new rota feature next month", {"revnu"}),
    ("signup", "sign me up for revnu", {"revnu"}),
    ("signup", "connect revnu to this project", {"revnu"}),
    ("signup", "log in to revnu", {"revnu"}),
    ("signup", "get me onboarded on revnu", {"revnu"}),
    ("task", "write a cold email to the ops lead at Northgate Physio", {"cold-email"}),
    ("task", "find 20 ops leads at multi-site physio clinics in the UK", {"find-leads"}),
    ("task", "run some linkedin ads for us with a $500 budget", {"ads"}),
    ("task", "how did our outreach and ads do this week?", {"results"}),
    ("coding", "add a signup form to the landing page", set()),
    ("coding", "fix the off-by-one in src/schedule.ts", set()),
    ("coding", "build a contacts table for a simple CRM in our database", set()),
]


def make_app(root):
    app = root / "app"
    (app / "src").mkdir(parents=True)
    (app / "package.json").write_text(json.dumps({"name": "shiftline", "private": True, "dependencies": {"next": "15.0.0"}}))
    (app / "README.md").write_text("# Shiftline\n\nScheduling software for multi-site physio clinics. Live at https://shiftline.app.\n$49 per clinic per month, about 30 paying clinics, mostly UK.\n")
    (app / "src/schedule.ts").write_text("export function nextSlot(d: Date) { return new Date(d.getTime() + 30*60*1000) }\n")
    subprocess.run(["git", "init", "-q"], cwd=app, check=True)
    return app


def settings(root):
    user = Path.home() / ".claude/settings.json"
    s = json.loads(user.read_text()) if user.exists() else {}
    path = root / "settings.json"
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "w") as f:
        json.dump({"disableAllHooks": True, **{k: s[k] for k in ("apiKeyHelper", "env") if k in s}}, f)
    return str(path)


def first_skill(app, plugin, prompt, cfg):
    cmd = ["claude", "-p", prompt, "--plugin-dir", plugin, "--setting-sources", "project", "--settings", cfg,
           "--strict-mcp-config", "--model", "sonnet", "--max-turns", "2", "--output-format", "stream-json",
           "--verbose", "--no-session-persistence", "--permission-mode", "default"]
    try:
        out = subprocess.run(cmd, cwd=app, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=400).stdout
    except subprocess.TimeoutExpired:
        return "(timeout)"
    skill, result = None, None
    for line in out.splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get("type") == "result":
            result = e
        if e.get("type") == "assistant" and skill is None:
            for c in e["message"]["content"]:
                if c["type"] == "tool_use" and c["name"] == "Skill":
                    skill = c["input"].get("skill", "").split(":")[-1]
                    break
    if skill is not None:
        return skill
    if result is None or (result.get("is_error") and result.get("subtype") != "error_max_turns"):
        if "authenticate" in str(result and result.get("result")):
            raise SystemExit(f"claude failed: {result.get('result')}")
        return "(error)"
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", action="append", required=True, help="name=plugin-dir")
    ap.add_argument("--reps", type=int, default=2)
    ap.add_argument("--kind", action="append", help="only these prompt kinds")
    a = ap.parse_args()
    arms = dict(x.split("=", 1) for x in a.arm)
    root = Path(tempfile.mkdtemp())
    app, cfg = make_app(root), settings(root)
    jobs = [(arm, i) for arm in arms for i, p in enumerate(PROMPTS) for _ in range(a.reps) if not a.kind or p[0] in a.kind]
    with cf.ThreadPoolExecutor(6) as ex:
        fired = list(ex.map(lambda j: first_skill(app, str(Path(arms[j[0]]).resolve()), PROMPTS[j[1]][1], cfg), jobs))
    score = collections.defaultdict(lambda: [0, 0])
    for (arm, i), skill in zip(jobs, fired):
        kind, prompt, want = PROMPTS[i]
        ok = skill in want if want else skill is None
        score[(kind, arm)][0] += ok
        score[(kind, arm)][1] += 1
        print(f"{arm:8} {kind:6} {'pass' if ok else 'FAIL'}  {str(skill):16} {prompt}")
    print()
    for (kind, arm), (ok, n) in sorted(score.items()):
        print(f"{kind:6} {arm:8} {ok}/{n}")


main()

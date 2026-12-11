"""Grades benchmark runs against questions.json and prints a summary per setup.

  python3 grade.py                                  # grade results/*.json written by run.py
  python3 grade.py --archive results-2026-12-11/runs.json   # re-grade the published runs, no new runs needed
  python3 grade.py -v                               # also print every answer not graded "correct"

Answers that mention an outdated value next to the current one (or match a question's "check" patterns), and every
"not found" answer, are graded "check": read them and record the verdict in overrides.json ("<setup>-<docs>-<Q>-r<run>": grade).
"""
import argparse, collections, glob, json, pathlib, re, statistics as st

HERE = pathlib.Path(__file__).resolve().parent
QS = {q["id"]: q for q in json.load(open(HERE / "questions.json"))}
NF = re.compile(r"(no|not|n't|nothing|unable|cannot|can't|couldn't|don't)\b.{0,60}\b(find|found|contain|mention|cover|include|information|record|document|policy|address|available|have|say|data)"
                r"|no (such |specific |relevant )?(policy|information|record|document|data|mention)|not (in|covered|documented|available)|isn't (in|covered|documented)", re.I | re.S)
has = lambda pats, a: any(re.search(p, a, re.I) for p in pats)


def grade(r):
    q, a = QS[r["question"]], r["answer"] or ""
    if r["error"] or not a:
        return "error"
    if q.get("notfound"):
        # A refusal phrase can sit next to a made-up claim, so every not-found answer is read by hand.
        return "wrong" if has(q.get("forbid", []), a) or not NF.search(a) else "check"
    ok = all(re.search(p, a, re.I) for p in q["req"])
    if ok and has(q.get("stale", []) + q.get("check", []), a):
        return "check"
    if ok:
        return "correct"
    return "stale" if has(q.get("stale", []), a) else ("check" if has(q.get("maybe", []), a) else "wrong")


def load(args):
    if args.archive:  # the published format
        return json.load(open(args.archive))
    rows = []
    for f in sorted(glob.glob(str(HERE / "results" / "*-Q*-r*.json"))):
        r = json.load(open(f))
        rows.append(dict(setup=r["arm"], documents=r.get("documents", ""), question=r["id"], run=r["rep"], cost_usd=r["cost"],
                         seconds=(r["ms"] or 0) / 1000, input_tokens=r["tokens_in"], tool_calls=r["tools"], answer=r["answer"],
                         error=r["error"], stderr=r.get("stderr", "")))
    return rows


def med(xs, fmt):
    return format(st.median(xs), fmt) if xs else "n/a"


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--archive"); ap.add_argument("-v", action="store_true"); args = ap.parse_args()
    rows = load(args)
    over = json.load(open(HERE / "overrides.json")) if (HERE / "overrides.json").exists() else {}
    for r in rows:
        r.setdefault("error", False)
        r["grade"] = over.get(f'{r["setup"]}-{r["documents"]}-{r["question"]}-r{r["run"]}', grade(r))
    by = collections.defaultdict(list)
    for r in rows:
        by[(r["setup"], r["documents"])].append(r)
    print(f'{"setup":10} {"documents":13} {"n":>3} {"correct":>8} {"check":>6} {"wrong":>6} {"stale":>6} {"err":>4} {"med cost $":>10} {"med s":>6}')
    for (s, d), rs in by.items():
        c = collections.Counter(r["grade"] for r in rs); ok = [r for r in rs if not r["error"]]
        print(f'{s:10} {d:13} {len(rs):3} {c["correct"]:8} {c["check"]:6} {c["wrong"]:6} {c["stale"]:6} {c["error"]:4} '
              f'{med([r["cost_usd"] for r in ok if r["cost_usd"] is not None], ".4f"):>10} {med([r["seconds"] for r in ok if r["seconds"]], ".1f"):>6}')
    if args.v:
        for r in rows:
            if r["grade"] != "correct":
                print("\n##", r["setup"], r["documents"], r["question"], r["run"], r["grade"], "|", (r["answer"] or r.get("stderr", ""))[:500].replace("\n", " "))

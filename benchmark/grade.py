"""Scores results/*.json against questions.json; prints a summary table per setup and writes graded.json."""
import json, re, glob, statistics as st, collections, sys, pathlib
B = pathlib.Path(__file__).resolve().parent
QS = {q["id"]: q for q in json.load(open(B / "questions.json"))}
NF = re.compile(r"(no|not|n't|nothing|unable|cannot|can't|couldn't|don't)\b.{0,60}\b(find|found|contain|mention|cover|include|information|record|document|policy|address|available|have|say|data)|no (such |specific |relevant )?(policy|information|record|document|data|mention)|not (in|covered|documented|available)|isn't (in|covered|documented)", re.I | re.S)
def grade(r):
    q, a = QS[r["id"]], r["answer"] or ""
    if r["error"] or not a: return "error"
    if q.get("notfound"):
        bad = any(re.search(p, a, re.I) for p in q.get("forbid", []))
        return "correct" if NF.search(a) and not bad else "wrong"
    ok = all(re.search(p, a, re.I) for p in q["req"])
    stale = any(re.search(p, a, re.I) for p in q.get("stale", []))
    if ok and stale: return "check"          # mentions both; reviewed by hand
    return "correct" if ok else ("stale" if stale else "wrong")
rows = []
for f in sorted(glob.glob(str(B / "results" / "*.json"))):
    r = json.load(open(f)); r["grade"] = grade(r); rows.append(r)
over = json.load(open(B / "overrides.json")) if (B / "overrides.json").exists() else {}
for r in rows:
    k = f'{r["arm"]}-{r["id"]}-r{r["rep"]}'
    if k in over: r["grade"] = over[k]
json.dump(rows, open(B / "graded.json", "w"), indent=1)
by = collections.defaultdict(list)
for r in rows: by[r["arm"]].append(r)
print(f'{"setup":10} {"n":>3} {"correct":>8} {"stale":>6} {"wrong":>6} {"check":>6} {"err":>4} {"med cost $":>10} {"med s":>6} {"p90 s":>6} {"med in-tok":>10} {"med calls":>9}')
for arm, rs in by.items():
    c = collections.Counter(r["grade"] for r in rs); ok = [r for r in rs if not r["error"]]
    cost = [r["cost"] for r in ok if r["cost"] is not None]; secs = sorted(r["ms"] / 1000 for r in ok if r["ms"])
    print(f'{arm:10} {len(rs):3} {c["correct"]/len(rs):8.0%} {c["stale"]:6} {c["wrong"]:6} {c["check"]:6} {c["error"]:4} {st.median(cost):10.4f} {st.median(secs):6.1f} {secs[int(0.9*(len(secs)-1))]:6.1f} {st.median(r["tokens_in"] for r in ok):10.0f} {st.median(len(r["tools"]) for r in ok):9.0f}')
if "-v" in sys.argv:
    for r in rows:
        if r["grade"] != "correct": print("\n##", r["arm"], r["id"], r["rep"], r["grade"], "|", (r["answer"] or r["stderr"])[:500].replace("\n", " "))

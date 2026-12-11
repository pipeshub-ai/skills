"""Runs each benchmark question through each setup with headless Claude Code and saves one JSON file per run.

Setups:
  alone     Claude with no tools.
  files     Claude Code's Read/Grep/Glob (plus pdftotext/unzip/grep for PDF and Word) in a folder of the documents.
  pipeshub  PipesHub's MCP server only.
  plugin    The PipesHub Claude Code plugin from this repo (skill + MCP), using a token instead of the browser sign-in.
  pasted    Every document's text pasted into the prompt.

Usage (Claude Code must be signed in):
  export PIPESHUB_URL=https://app.pipeshub.com PIPESHUB_TOKEN=...   # read-only token for the account that owns the documents
  python3 run.py --docs ./office --text ./corpus --setups alone,files,pipeshub,plugin,pasted --reps 2
"""
import argparse, hashlib, json, os, pathlib, shutil, subprocess, sys, tempfile, concurrent.futures as cf

HERE = pathlib.Path(__file__).resolve().parent
BASE = ("You are the internal assistant for Quillfeather Logistics. Answer the employee's question from the company's documents, "
        "using the tools you have. Cite the document(s) you used. If the documents do not contain the answer, say so plainly instead of guessing. Keep the answer short.")
ALONE = ("You are the internal assistant for Quillfeather Logistics. Answer the employee's question. "
         "If you do not know the answer, say so plainly instead of guessing. Keep the answer short.")
READERS = "Bash(pdftotext:*),Bash(unzip:*),Bash(grep:*),Bash(ls:*),Bash(cat:*),Bash(head:*),Bash(sed:*),Bash(xargs:*),Bash(find:*)"


def setups(a, work):
    url = os.environ["PIPESHUB_URL"].rstrip("/") + "/mcp"
    mcp = work / "pipeshub-mcp.json"
    mcp.write_text(json.dumps({"mcpServers": {"pipeshub": {"type": "http", "url": url, "headers": {"Authorization": "Bearer ${PIPESHUB_TOKEN}"}}}}))
    plugin = work / "plugin"  # this repo's plugin, with token auth so it runs unattended
    shutil.copytree(HERE.parent / ".claude-plugin", plugin / ".claude-plugin", dirs_exist_ok=True)
    shutil.copytree(HERE.parent / "skills", plugin / "skills", dirs_exist_ok=True)
    pj = json.loads((plugin / ".claude-plugin" / "plugin.json").read_text()); pj["mcpServers"] = json.loads(mcp.read_text())["mcpServers"]; (plugin / ".claude-plugin" / "plugin.json").write_text(json.dumps(pj))
    pasted = work / "pasted.txt"
    pasted.write_text("".join(f"\n=== FILE: {f.name} ===\n{f.read_text()}" for f in sorted(pathlib.Path(a.text).glob("*.md"))))
    in_ph = " The company documents are in PipesHub, available through the pipeshub tools."
    return {
        "alone": dict(cwd=work, base=ALONE, args=["--tools", ""]),
        "files": dict(cwd=pathlib.Path(a.docs).resolve(), args=["--tools", "Read,Grep,Glob,Bash", "--allowedTools", READERS],
                      extra=" The company documents are the files in the current directory. You may use shell tools such as pdftotext, unzip or grep to read them."),
        "pipeshub": dict(cwd=work, args=["--tools", "", "--mcp-config", str(mcp), "--allowedTools", "mcp__pipeshub"], extra=in_ph),
        "plugin": dict(cwd=work, nostrict=True, args=["--tools", "Skill", "--plugin-dir", str(plugin), "--allowedTools", "mcp__plugin_pipeshub_pipeshub,Skill"], extra=in_ph),
        "pasted": dict(cwd=work, args=["--tools", ""], stdin=pasted, extra=" All company documents are pasted into the message below the question."),
    }


def run(name, s, q, rep, model, out):
    f = out / f"{name}-{q['id']}-r{rep}.json"
    if f.exists():
        return
    # No setting sources: hooks or settings inside the documents folder must not run.
    cmd = (["claude", "-p", q["q"], "--model", model, "--setting-sources", ""] + ([] if s.get("nostrict") else ["--strict-mcp-config"])
           + ["--no-session-persistence", "--output-format", "stream-json", "--verbose", "--append-system-prompt", s.get("base", BASE) + s.get("extra", "")] + s["args"])
    env = dict(os.environ, ENABLE_CLAUDEAI_MCP_SERVERS="false")  # keep your claude.ai connectors out of the run
    stdin = {"input": s["stdin"].read_text()} if s.get("stdin") else {"stdin": subprocess.DEVNULL}
    try:
        p = subprocess.run(cmd, cwd=s["cwd"], env=env, capture_output=True, text=True, timeout=900, **stdin)
    except (subprocess.SubprocessError, OSError) as e:  # a timeout or launch failure is a failed run, not a crash
        p = subprocess.CompletedProcess(cmd, -1, "", f"{type(e).__name__}: {e}")
    tools, final = [], {}
    for line in p.stdout.splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get("type") == "assistant":
            tools += [c.get("name") for c in e["message"].get("content", []) if c.get("type") == "tool_use"]
        if e.get("type") == "result":
            final = e
    u = final.get("usage", {})
    f.write_text(json.dumps(dict(arm=name, id=q["id"], rep=rep, model=model, answer=final.get("result", ""), cost=final.get("total_cost_usd"),
                                 ms=final.get("duration_ms"), turns=final.get("num_turns"), tools=tools,
                                 tokens_in=u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0) + u.get("cache_read_input_tokens", 0),
                                 tokens_out=u.get("output_tokens", 0), error=bool(final.get("is_error")) or p.returncode != 0,
                                 stderr=(p.stderr or "")[-2000:]), indent=1))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--docs", required=True, help="folder of documents for the 'files' setup (PDF/Word or Markdown)")
    ap.add_argument("--text", required=True, help="folder of the same documents as Markdown, for the 'pasted' setup")
    ap.add_argument("--setups", default="alone,files,pipeshub,plugin,pasted")
    ap.add_argument("--reps", type=int, default=2)
    ap.add_argument("--model", default="sonnet")
    ap.add_argument("--only", help="comma-separated question ids, e.g. Q09,Q10")
    ap.add_argument("--out", default=str(HERE / "results"))
    a = ap.parse_args()
    out = pathlib.Path(a.out); out.mkdir(exist_ok=True)
    # Resuming reuses finished runs, so refuse to mix runs from a different model, question set or document set.
    def digest(folder):  # names and contents, so any edit to a document changes it
        h = hashlib.sha256()
        root = pathlib.Path(folder)
        for f in sorted(p for p in root.rglob("*") if p.is_file()):  # nested folders too: file search reaches them
            h.update(str(f.relative_to(root)).encode() + b"\0" + hashlib.sha256(f.read_bytes()).digest())
        return h.hexdigest()
    ident = dict(model=a.model, questions=hashlib.sha256((HERE / "questions.json").read_bytes()).hexdigest(), docs=digest(a.docs), text=digest(a.text),
                 pipeshub_url=os.environ.get("PIPESHUB_URL", ""))
    mf = out / "manifest.json"
    if mf.exists() and json.loads(mf.read_text()) != ident:
        sys.exit(f"{out} holds runs from a different experiment (see manifest.json). Use another --out folder.")
    if not mf.exists() and any(out.glob("*-Q*-r*.json")):
        sys.exit(f"{out} holds runs with no manifest.json, so they can't be checked. Use another --out folder.")
    mf.write_text(json.dumps(ident, indent=1))
    work = pathlib.Path(tempfile.mkdtemp(prefix="pipeshub-bench-"))
    S = setups(a, work)
    qs = [q for q in json.load(open(HERE / "questions.json")) if not a.only or q["id"] in a.only.split(",")]
    jobs = [(n, q, r) for r in range(1, a.reps + 1) for q in qs for n in a.setups.split(",")]
    with cf.ThreadPoolExecutor(4) as ex:
        for f in cf.as_completed([ex.submit(run, n, S[n], q, r, a.model, out) for n, q, r in jobs]):
            f.result()
    print("done", len(jobs), "runs in", out)

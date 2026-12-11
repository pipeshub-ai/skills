import html, pathlib, re, sys
src, dst = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); dst.mkdir(exist_ok=True)
def conv(t):
    out, rows = [], []
    def flush():
        if rows:
            out.append("<table border='1'>" + "".join("<tr>" + "".join(f"<td>{html.escape(c.strip())}</td>" for c in r.strip("|").split("|")) + "</tr>" for r in rows if not re.match(r"^\|\s*-", r)) + "</table>"); rows.clear()
    for line in t.splitlines():
        if line.startswith("|"): rows.append(line); continue
        flush()
        m = re.match(r"^(#+) (.*)", line)
        if m: out.append(f"<h{len(m[1])}>{html.escape(m[2])}</h{len(m[1])}>")
        elif line.startswith("- "): out.append(f"<li>{html.escape(line[2:])}</li>")
        elif line.strip(): out.append(f"<p>{html.escape(line)}</p>")
    flush(); return "<html><body>" + "\n".join(out) + "</body></html>"
for f in src.glob("*.md"): (dst / (f.stem + ".html")).write_text(conv(f.read_text()))

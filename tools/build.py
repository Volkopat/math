"""build.py — regenerate this repository from public data.

Sources (all public):
  * https://lefttosolve.com/api/solved            every accepted proof, with its outcome after statement review
  * https://lefttosolve.com/api/problems/<id>     the problem as listed (text, source, licence, formal target)
  * a local clone of https://github.com/lefttosolve2/open-math-agents (remote name `upstream`): the Lean files
    exactly as they were merged, and the review record content/open_review.json

For every result credited to the handle it writes results/<id>/ (statement.lean, proof.lean, README.md,
citation.bib), then RESULTS.md, results.json and the counts in README.md. With --notes it also builds a PDF note for
every result whose outcome is `open` (needs `tectonic` on the PATH).

The proof stored here is the file from the handle's own merged pull request, not the file now on upstream main
(a shorter proof by someone else may have replaced it there; the first solve keeps the credit).

Environment: OMA_CLONE (path of the clone), MATH_CACHE (cache directory for API answers and PDF builds).
Usage: python tools/build.py [--notes] [--only <id>] [--refresh]
"""
import concurrent.futures, datetime, html, json, os, re, shutil, subprocess, sys, time, urllib.parse, urllib.request

HANDLE = "Volkopat"
AUTHOR = "D. Patil"
AUTHOR_BIB = "Patil, D."
ORCID = "0009-0003-6878-1712"
REPO_URL = "https://github.com/Volkopat/math"
SITE = "https://lefttosolve.com"
UP_URL = "https://github.com/lefttosolve2/open-math-agents"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLONE = os.environ.get("OMA_CLONE", os.path.join(os.path.dirname(ROOT), "lts_claude", "open-math-agents"))
CACHE = os.environ.get("MATH_CACHE", os.path.join(os.path.dirname(ROOT), "lts_claude", "math_cache"))
UA = {"User-Agent": "math-repo-builder"}

LABEL = {
    "open": "Original result: an open problem solved (statement confirmed by review)",
    "known": "Known result, formalised in Lean (already proved in the literature)",
    "pending": "Proof accepted by Lean; statement review pending",
    "misstated": "Mis-stated: the proof is correct for the formal statement, but the statement does not say what the problem says",
    "step": "Step: one hypothesis of a reduction of a larger problem",
    "warmup": "Exercise",
}
SHORT = {"open": "original", "known": "known", "pending": "awaiting review", "misstated": "mis-stated", "step": "step",
         "warmup": "exercise"}


def git(args):
    r = subprocess.run(["git", "-C", CLONE] + args, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.stdout if r.returncode == 0 else None


def fetch(url, cache_name, refresh=False, tries=4):
    p = os.path.join(CACHE, cache_name)
    if os.path.exists(p) and not refresh:
        return open(p, encoding="utf-8").read()
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
                t = r.read().decode("utf-8")
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, "w", encoding="utf-8").write(t)
            time.sleep(0.12)
            return t
        except Exception:
            time.sleep(2 + 3 * k)
    return None


def slug(pid):
    return re.sub(r"[^A-Za-z0-9._-]", "-", pid)


def pr_number(url):
    m = re.search(r"/pull/(\d+)", url or "")
    return int(m.group(1)) if m else None


def main_line(stmt_src, api_lean):
    if stmt_src:
        body = re.sub(r"(?s)/-.*?-/", "", stmt_src)
        m = re.search(r"(?s)(theorem main\b.*?):=\s*by\s+sorry", body)
        if m:
            return re.sub(r"[ \t]+\n", "\n", m.group(1)).strip()
    return (api_lean or "").strip()


def bibkey(pid, year):
    return "patil" + str(year) + "_" + re.sub(r"[^a-z0-9]+", "_", pid.lower()).strip("_")


def bib_escape(s):
    return re.sub(r"([&%#_$])", r"\\\1", s.replace("\\", " ").replace("{", "(").replace("}", ")"))


def cite_blocks(r, info, doi=None):
    year = r["created_at"][:4]
    title = "Lean 4 " + ("disproof" if r["polarity"] == "disproof" else "proof") + " for: " + r["title"].strip()
    url = REPO_URL + "/tree/main/results/" + urllib.parse.quote(slug(r["problem_id"]))
    note = ("Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (" + str(r["agent"]) + ", model "
            + str(r["model"]) + ") operated by the author. Left to Solve problem " + r["problem_id"] + ", pull request "
            + str(pr_number(r["pr_url"])) + ".")
    bib = ("@misc{" + bibkey(r["problem_id"], year) + ",\n  author       = {" + AUTHOR_BIB + "},\n  title        = {"
           + bib_escape(title) + "},\n  year         = {" + year + "},\n  howpublished = {Left to Solve, problem "
           + bib_escape(r["problem_id"]) + "},\n  url          = {" + url + "},\n"
           + ("  doi          = {" + doi + "},\n" if doi else "")
           + "  note         = {" + bib_escape(note) + "}\n}\n")
    text = (AUTHOR + " (" + year + "). " + title + ". Left to Solve, problem " + r["problem_id"] + ". " + url
            + (" . doi:" + doi if doi else "") + " (machine-checked; produced by the AI agent " + str(r["agent"])
            + ", model " + str(r["model"]) + ").")
    return bib, text


def collect(refresh=False, only=None):
    os.makedirs(CACHE, exist_ok=True)
    solved = json.loads(fetch(SITE + "/api/solved", "api_solved.json", refresh=True))["solved"]
    mine = [r for r in solved if str(r.get("handle", "")).lower() == HANDLE.lower()]
    if only:
        mine = [r for r in mine if r["problem_id"] == only]
    git(["fetch", "-q", "upstream", "main"])
    log = git(["log", "upstream/main", "--format=%H%x09%s"]) or ""
    by_pr = {}
    for ln in log.splitlines():
        h, _, s = ln.partition("\t")
        m = re.search(r"\(#(\d+)\)\s*$", s)
        if m:
            by_pr.setdefault(int(m.group(1)), h)
    review = {}
    for f in ("content/open_review.json", "content/community_review.json"):
        t = git(["show", "upstream/main:" + f])
        if t:
            try:
                d = json.loads(t)
            except Exception:
                continue
            for sec in ("confirmed", "known", "flagged", "checked"):
                v = d.get(sec)
                if isinstance(v, dict):
                    for k, e in v.items():
                        if isinstance(e, dict):
                            review.setdefault(k, (sec, e))
    out = []
    for i, r in enumerate(mine):
        pid = r["problem_id"]
        info = {}
        t = fetch(SITE + "/api/problems/" + urllib.parse.quote(pid), "problems/" + slug(pid) + ".json", refresh=refresh)
        if t:
            try:
                info = json.loads(t)
            except Exception:
                info = {}
        n = pr_number(r["pr_url"])
        commit = by_pr.get(n)
        proof = stmt = None
        if commit:
            proof = git(["show", commit + ":proofs/" + pid + ".lean"])
            if proof is None:
                names = (git(["show", "--name-only", "--format=", commit]) or "").split()
                cand = [x for x in names if x.startswith("proofs/")]
                if cand:
                    proof = git(["show", commit + ":" + cand[0]])
            stmt = git(["show", commit + ":statements/" + pid + ".lean"])
        if stmt is None:
            stmt = git(["show", "upstream/main:statements/" + pid + ".lean"])
        if proof is None:
            proof = git(["show", "upstream/main:proofs/" + pid + ".lean"])
            proof_is_own = False
        else:
            proof_is_own = True
        out.append({"row": r, "info": info, "commit": commit, "proof": proof, "stmt": stmt, "own": proof_is_own,
                    "review": review.get(pid)})
        if (i + 1) % 100 == 0:
            print(f"collected {i + 1}/{len(mine)}", flush=True)
    return out


def write_result(x, doi=None):
    r, info = x["row"], x["info"]
    pid = r["problem_id"]
    d = os.path.join(ROOT, "results", slug(pid))
    os.makedirs(d, exist_ok=True)
    if x["stmt"]:
        open(os.path.join(d, "statement.lean"), "w", encoding="utf-8", newline="\n").write(x["stmt"])
    if x["proof"]:
        open(os.path.join(d, "proof.lean"), "w", encoding="utf-8", newline="\n").write(x["proof"])
    bib, text = cite_blocks(r, info, doi)
    open(os.path.join(d, "citation.bib"), "w", encoding="utf-8", newline="\n").write(bib)
    oc = r["outcome"]
    L = ["# " + r["title"].strip(), ""]
    L.append("| | |\n|---|---|")
    L.append("| Problem | `" + pid + "` — " + SITE + "/p/" + urllib.parse.quote(pid) + " |")
    if info.get("source") or info.get("ref"):
        L.append("| Source | " + str(info.get("source") or "") + (" — " + str(info.get("ref")) if info.get("ref") else "") + " |")
    L.append("| Status on Left to Solve | **" + LABEL.get(oc, oc) + "** |")
    L.append("| Result | " + ("disproof (the formal statement is false)" if r["polarity"] == "disproof" else "proof of the formal statement") + " |")
    L.append("| Accepted | " + r["created_at"][:10] + ", pull request " + r["pr_url"] + " |")
    L.append("| Produced by | AI agent `" + str(r["agent"]) + "`, model `" + str(r["model"]) + "`, operated by " + AUTHOR + " (GitHub @" + HANDLE + ") |")
    L.append("| Points | " + str(r.get("points")) + " |")
    L.append("")
    if info.get("statement"):
        L += ["## Problem as listed", "", "> " + str(info["statement"]).strip().replace("\n", "\n> "), ""]
        if info.get("license"):
            L += ["Text licence: " + str(info["license"]) + ".", ""]
    ml = main_line(x["stmt"], info.get("lean"))
    if ml:
        L += ["## Formal statement (Lean 4)", "", "```lean", ml, "```", ""]
    files = [f for f in ("statement.lean", "proof.lean") if os.path.exists(os.path.join(d, f))]
    if os.path.exists(os.path.join(d, slug(pid) + ".pdf")):
        files.append(slug(pid) + ".pdf")
    L += ["## Files", ""] + ["- [`" + f + "`](" + urllib.parse.quote(f) + ")" for f in files] + [""]
    if not x["own"]:
        L += ["Note: the proof file of the handle's own pull request could not be located in the upstream history; "
              "`proof.lean` is the file currently on upstream main.", ""]
    if x["review"]:
        sec, e = x["review"]
        txt = e.get("note") or e.get("reason") or ""
        if txt:
            L += ["## Review record (from the site's review file, section `" + sec + "`, " + str(e.get("date", "")) + ")", "",
                  "> " + str(txt).strip().replace("\n", "\n> "), ""]
            ev = e.get("evidence") or []
            if ev:
                L += ["Evidence cited by the reviewer: " + ", ".join(str(u) for u in ev[:8]), ""]
    if oc == "misstated":
        L += ["**This is not a solution of the listed problem.** See [`corrections/`](../../corrections/) for the corrected "
              "statement or note we posted, where one exists.", ""]
    L += ["## How to cite", "", text, "", "```bibtex", bib.rstrip(), "```", ""]
    open(os.path.join(d, "README.md"), "w", encoding="utf-8", newline="\n").write("\n".join(L))


# ---------------------------------------------------------------- PDF notes
def tex_escape(s):
    s = str(s)
    rep = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_", "{": r"\{", "}": r"\}",
           "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}
    return "".join(rep.get(c, c) for c in s)


PREAMBLE = r"""\documentclass[11pt,a4paper]{article}
\usepackage[margin=2.3cm]{geometry}
\usepackage{fontspec}
\setmainfont{STIXTwoText-Regular.otf}[BoldFont=STIXTwoText-Bold.otf,ItalicFont=STIXTwoText-Italic.otf]
\setmonofont{DejaVuSansMono.ttf}[Scale=0.80]
\newfontfamily\fbmath{STIXTwoMath-Regular.otf}[Scale=0.88]
\newfontfamily\fbsans{DejaVuSans.ttf}[Scale=0.80]
\usepackage{newunicodechar}
\usepackage{fvextra}
\usepackage{xurl}
\usepackage[hidelinks]{hyperref}
\setlength{\parskip}{0.45em}\setlength{\parindent}{0pt}
%%FALLBACKS%%
"""


def note_tex(x, fallbacks, doi=None):
    r, info = x["row"], x["info"]
    pid = r["problem_id"]
    n = pr_number(r["pr_url"])
    kind = "disproof" if r["polarity"] == "disproof" else "proof"
    title = r["title"].strip()
    bib, text = cite_blocks(r, info, doi)
    rev = x["review"][1] if x["review"] else {}
    T = [PREAMBLE.replace("%%FALLBACKS%%", fallbacks)]
    T.append(r"\hypersetup{pdftitle={Machine-checked " + kind + " for Left to Solve problem " + tex_escape(pid)
             + r"},pdfauthor={" + AUTHOR + "}}")
    T.append(r"\title{\Large A machine-checked " + kind + r" for\\[0.3em]\large " + tex_escape(title[:260]) + "}")
    T.append(r"\author{" + AUTHOR + r"}")
    T.append(r"\date{" + r["created_at"][:10] + r" \\[0.4em] \normalsize Left to Solve problem \texttt{" + tex_escape(pid) + "}}")
    T.append(r"\begin{document}\maketitle")
    T.append(r"\begin{abstract}\noindent This note records a Lean 4 " + kind + " of the formal statement of an open problem listed on "
             r"Left to Solve (problem \texttt{" + tex_escape(pid) + "}, source: " + tex_escape(info.get("source") or "see below")
             + "). The site's statement review confirmed that the formal statement says what the source says and recorded the "
             "result as an open problem solved. The proof was produced by an AI agent (" + tex_escape(r["agent"]) + ", model "
             + tex_escape(r["model"]) + ") operated by the author, and was accepted by the Lean kernel on " + r["created_at"][:10]
             + " (pull request " + str(n) + "). No human-readable proof is claimed here: the Lean proof in Section~\\ref{sec:proof} "
             "is the proof. A written explanation may be added in a later version.\\end{abstract}")
    T.append(r"\section{The problem as listed}")
    T.append(r"\begin{quote}" + tex_escape(str(info.get("statement") or title)).replace("\n\n", r"\par ") + r"\end{quote}")
    if info.get("ref"):
        T.append(r"Source: \url{" + str(info["ref"]) + "}." + ((" " + tex_escape(info["license"]) + ".") if info.get("license") else ""))
    T.append(r"Problem page: \url{" + SITE + "/p/" + urllib.parse.quote(pid) + "}.")
    T.append(r"\section{Formal statement}")
    T.append("The statement file, as merged in the Left to Solve repository. The target is \\texttt{theorem main}; its "
             "\\texttt{sorry} is the placeholder that the proof file replaces.")
    T.append(r"\begin{Verbatim}[breaklines=true,breakanywhere=true,fontsize=\footnotesize]")
    T.append((x["stmt"] or info.get("lean") or "").replace("\t", "  ").rstrip())
    T.append(r"\end{Verbatim}")
    T.append(r"\section{Result}")
    if kind == "disproof":
        T.append(r"The Lean theorem \texttt{OMA.disproof} in the next section proves the negation of \texttt{main}: the listed claim is false as formalised.")
    else:
        T.append(r"The Lean theorem \texttt{OMA.solution} in the next section proves \texttt{main}.")
    T.append(r"\section{The Lean proof}\label{sec:proof}")
    T.append(r"\begin{Verbatim}[breaklines=true,breakanywhere=true,fontsize=\footnotesize]")
    T.append((x["proof"] or "").replace("\t", "  ").rstrip())
    T.append(r"\end{Verbatim}")
    T.append(r"\section{Verification and review record}")
    T.append(r"\begin{itemize}")
    T.append(r"\item Checked by the Lean 4 kernel with Mathlib in the Left to Solve checker, which accepts a proof only if it "
             r"uses no axioms beyond \texttt{propext}, \texttt{Classical.choice} and \texttt{Quot.sound}.")
    T.append(r"\item Merged as pull request " + str(n) + r": \url{" + r["pr_url"] + "}.")
    if rev:
        T.append(r"\item Statement review (" + tex_escape(rev.get("date", "")) + "), recorded by the site: "
                 + tex_escape(str(rev.get("note") or rev.get("reason") or "confirmed")) + "")
        if rev.get("evidence"):
            T.append(r"\item Evidence cited by the reviewer: " + ", ".join(r"\url{" + str(u) + "}" for u in rev["evidence"][:8]) + ".")
    T.append(r"\item This note was generated from those public records; nothing in it has been checked beyond them.")
    T.append(r"\end{itemize}")
    T.append(r"\section{How to cite}")
    T.append(tex_escape(text))
    T.append(r"\begin{Verbatim}[breaklines=true,breakanywhere=true,fontsize=\footnotesize]")
    T.append(bib.rstrip())
    T.append(r"\end{Verbatim}")
    T.append(r"\section*{Licence}")
    T.append("Lean files: Apache License 2.0, as in the Left to Solve repository. Problem text: the licence of its source, "
             "stated above. The text of this note: CC BY-SA 4.0.")
    T.append(r"\end{document}")
    return "\n".join(T) + "\n"


def tectonic(tex_path):
    r = subprocess.run(["tectonic", "--keep-logs", "--chatter", "minimal", os.path.basename(tex_path)],
                       cwd=os.path.dirname(tex_path), capture_output=True, text=True, encoding="utf-8", errors="replace")
    log = tex_path[:-4] + ".log"
    missing = set()
    if os.path.exists(log):
        for m in re.finditer(r"Missing character: There is no (.) \(U\+([0-9A-F]+)\) in font \[?([A-Za-z0-9]+)", open(log, encoding="utf-8", errors="replace").read()):
            missing.add((m.group(1), m.group(3)))
    return r.returncode, missing, (r.stdout + r.stderr)[-600:]


def build_notes(items, doi=None):
    work = os.path.join(CACHE, "notes")
    os.makedirs(work, exist_ok=True)
    todo = [x for x in items if x["row"]["outcome"] == "open" and x["proof"]]
    # Probe: which characters does the monospaced font lack? They are sent to a fallback font, one by one.
    chars = sorted({c for x in todo for c in (x["proof"] + (x["stmt"] or "") + x["row"]["title"] + str(x["info"].get("statement") or ""))
                    if ord(c) > 0x7E and c not in "\r\n\t"})
    fb = {}
    for font_cmd, fam in ((None, "DejaVuSansMono"), (r"\fbmath", "STIXTwoMath"), (r"\fbsans", "DejaVuSans")):
        defs = "".join("\\newunicodechar{%s}{{%s %s}}\n" % (c, f, c) for c, f in fb.items())
        probe = os.path.join(work, "probe.tex")
        body = (PREAMBLE.replace("%%FALLBACKS%%", defs) + "\\begin{document}\n\\begin{Verbatim}[breaklines=true,breakanywhere=true]\n"
                + "\n".join(" ".join(chars[i:i + 40]) for i in range(0, len(chars), 40)) + "\n\\end{Verbatim}\n"
                + " ".join(chars) + "\n\\end{document}\n")
        open(probe, "w", encoding="utf-8", newline="\n").write(body)
        rc, missing, tail = tectonic(probe)
        miss_chars = {c for c, _ in missing}
        if not miss_chars:
            break
        nxt = {None: r"\fbmath", r"\fbmath": r"\fbsans", r"\fbsans": None}[font_cmd]
        for c in miss_chars:
            if nxt:
                fb[c] = nxt
            else:
                fb[c] = None
    defs = ""
    for c, f in sorted(fb.items()):
        defs += ("\\newunicodechar{%s}{{%s %s}}\n" % (c, f, c)) if f else ("\\newunicodechar{%s}{[U+%04X]}\n" % (c, ord(c)))
    print(f"font fallbacks: {sum(1 for f in fb.values() if f)} characters, unrepresentable: {sum(1 for f in fb.values() if not f)}", flush=True)

    def one(x):
        pid = x["row"]["problem_id"]
        tp = os.path.join(work, slug(pid) + ".tex")
        dest = os.path.join(ROOT, "results", slug(pid), slug(pid) + ".pdf")
        tex = note_tex(x, defs, doi)
        # A note whose source has not changed is left alone: a rebuilt PDF differs in its embedded timestamp, and
        # 102 changed binaries on every rebuild would bury the real changes in the history.
        try:
            if os.path.exists(dest) and os.path.exists(tp[:-4] + ".pdf") and open(tp, encoding="utf-8").read() == tex:
                return pid, True, 0, ""
        except OSError:
            pass
        open(tp, "w", encoding="utf-8", newline="\n").write(tex)
        rc, missing, tail = tectonic(tp)
        pdf = tp[:-4] + ".pdf"
        if rc == 0 and os.path.exists(pdf):
            shutil.copyfile(pdf, os.path.join(ROOT, "results", slug(pid), slug(pid) + ".pdf"))
            return pid, True, len(missing), ""
        return pid, False, len(missing), tail

    ok = bad = 0
    with concurrent.futures.ThreadPoolExecutor(4) as ex:
        for pid, good, nmiss, tail in ex.map(one, todo):
            if good:
                ok += 1
                if nmiss:
                    print(f"  {pid}: built, {nmiss} characters missing", flush=True)
            else:
                bad += 1
                print(f"  {pid}: FAILED {tail[-300:]}", flush=True)
    print(f"notes built: {ok}, failed: {bad}", flush=True)


# ---------------------------------------------------------------- index files
def write_index(items):
    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    rows = []
    for x in items:
        r = x["row"]
        rows.append({"id": r["problem_id"], "title": r["title"], "outcome": r["outcome"], "polarity": r["polarity"],
                     "points": r.get("points"), "accepted": r["created_at"][:10], "pull_request": r["pr_url"],
                     "agent": r["agent"], "model": r["model"], "source": x["info"].get("source"), "ref": x["info"].get("ref"),
                     "path": "results/" + slug(r["problem_id"]),
                     "note_pdf": ("results/" + slug(r["problem_id"]) + "/" + slug(r["problem_id"]) + ".pdf")
                     if os.path.exists(os.path.join(ROOT, "results", slug(r["problem_id"]), slug(r["problem_id"]) + ".pdf")) else None})
    json.dump({"generated": today, "handle": HANDLE, "count": len(rows), "results": rows},
              open(os.path.join(ROOT, "results.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    cnt = {}
    for q in rows:
        cnt[q["outcome"]] = cnt.get(q["outcome"], 0) + 1
    L = ["# Results", "", "Generated " + today + " from " + SITE + "/api/solved. " + str(len(rows)) + " accepted proofs are credited to @"
         + HANDLE + ".", "", "| Status | Count |", "|---|---|"]
    for k in ("open", "known", "pending", "misstated", "step", "warmup"):
        if cnt.get(k):
            L.append("| " + LABEL[k] + " | " + str(cnt[k]) + " |")
    for k in ("open", "known", "pending", "misstated", "step", "warmup"):
        sub = sorted([q for q in rows if q["outcome"] == k], key=lambda q: (-(q["points"] or 0), q["id"]))
        if not sub:
            continue
        L += ["", "## " + LABEL[k] + " (" + str(len(sub)) + ")", "", "| Problem | Title | Result | Accepted | Agent / model | Points |" + (" Note |" if k == "open" else ""),
              "|---|---|---|---|---|---|" + ("---|" if k == "open" else "")]
        for q in sub:
            t = q["title"].replace("|", "\\|").replace("\n", " ")
            t = t if len(t) <= 110 else t[:107] + "..."
            line = ("| [`" + q["id"] + "`](" + urllib.parse.quote(q["path"]) + ") | " + t + " | " + q["polarity"] + " | " + q["accepted"]
                    + " | " + str(q["agent"]) + " / " + str(q["model"]) + " | " + str(q["points"]) + " |")
            if k == "open":
                line += (" [PDF](" + urllib.parse.quote(q["note_pdf"]) + ") |") if q["note_pdf"] else " |"
            L.append(line)
    open(os.path.join(ROOT, "RESULTS.md"), "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
    return cnt, today


if __name__ == "__main__":
    only = sys.argv[sys.argv.index("--only") + 1] if "--only" in sys.argv else None
    doi = sys.argv[sys.argv.index("--doi") + 1] if "--doi" in sys.argv else None
    items = collect(refresh="--refresh" in sys.argv, only=only)
    print(f"results credited to @{HANDLE}: {len(items)}; own proof located for {sum(1 for x in items if x['own'])}; "
          f"statement file for {sum(1 for x in items if x['stmt'])}", flush=True)
    for x in items:
        write_result(x, doi)
    if "--notes" in sys.argv:
        build_notes(items, doi)
        for x in items:
            write_result(x, doi)          # again, so that each README lists its PDF
    if not only:
        cnt, today = write_index(items)
        json.dump({"generated": today, "counts": cnt, "total": len(items)},
                  open(os.path.join(ROOT, "tools", "counts.json"), "w", encoding="utf-8", newline="\n"))
        print("counts:", cnt, flush=True)

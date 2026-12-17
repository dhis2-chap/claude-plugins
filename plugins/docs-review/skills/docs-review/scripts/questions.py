"""Run the docs question set: let an agent answer each question from the docs alone, then
grade each answer against the question's facts.

Usage: uv run --with pyyaml python questions.py QUESTIONS_YAML [--include-proposed]
           [--ids a,b] [--story ID] [--model MODEL] [--grader-model MODEL] [--jobs N]
Run in WORKDIR after pick.py and fetch.py: it reads config.json and repos/.

1. Copies only the `docs` paths of every selected source (config.json) into docs_only/,
   so the answering agent cannot read code, tests or anything else in the repos.
2. For each question, runs `claude -p` in docs_only/ with only the Read, Grep and Glob
   tools, its own system prompt (no CLAUDE.md, no memory), no settings files, no MCP
   servers, and --restricted, which keeps the file tools inside docs_only/. The agent
   answers and names the files the answer came from.
3. A second `claude -p`, with no tools, compares the answer with the facts, one by one:
   held, missing or contradicted.

Outcome per question: `wrong` if any fact is contradicted, `correct` if every fact is
held, else `not found`. Writes questions_results.json and questions_results.md.
Only `current` questions are run unless --include-proposed is given: a proposed question
may hold a wrong fact, so its outcome is a trial, not a measurement.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date

import yaml

ANSWER_SYSTEM = """You answer questions about software using only the documentation files in the \
current directory. Search them with Grep and Glob and read them with Read. Do not use what you \
know from elsewhere: if the files do not answer the question, or only part of it, say what is \
missing. Never guess a command, option, value or file name. Each top-level folder is the docs of \
one repo, named after the repo."""

ANSWER_SCHEMA = {
    "type": "object",
    "properties": {
        "answer": {"type": "string", "description": "the answer, as the docs give it"},
        "found": {"type": "string", "enum": ["yes", "partly", "no"]},
        "files": {"type": "array", "items": {"type": "string"},
                  "description": "the files the answer came from, relative to the current directory"},
    },
    "required": ["answer", "found", "files"],
}

GRADE_SYSTEM = """You compare an answer with a list of facts. For each fact, say whether the \
answer holds it (states it, or something that means the same), misses it (does not say it), or \
contradicts it (says something that cannot be true if the fact is true, such as another command, \
option or value). An answer that says more than the facts is fine. Judge only against the facts \
given, not against what you know."""

GRADE_SCHEMA = {
    "type": "object",
    "properties": {
        "facts": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "fact": {"type": "string"},
                    "verdict": {"type": "string", "enum": ["held", "missing", "contradicted"]},
                    "why": {"type": "string"},
                },
                "required": ["fact", "verdict", "why"],
            },
        },
    },
    "required": ["facts"],
}

ISOLATION = ["--setting-sources", "", "--strict-mcp-config", "--no-session-persistence", "--restricted"]


def claude(prompt, system, schema, tools, model, cwd):
    """Run `claude -p` and return (structured output, cost in USD). Raises on failure."""
    cmd = ["claude", "-p", prompt, "--system-prompt", system, "--tools", tools, "--model", model,
           "--output-format", "json", "--json-schema", json.dumps(schema), *ISOLATION]
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=900)
    try:
        out = json.loads(r.stdout)
    except json.JSONDecodeError:
        raise RuntimeError(f"claude -p failed: {(r.stderr or r.stdout).strip()[-300:]}") from None
    if out.get("is_error") or not out.get("structured_output"):
        raise RuntimeError(f"claude -p failed: {str(out.get('result'))[-300:]}")
    return out["structured_output"], out.get("total_cost_usd") or 0.0


def copy_docs(cfg, dest):
    """Copy the docs paths of every source into dest/<source name>/. Returns the file count."""
    if os.path.isdir(dest):
        shutil.rmtree(dest)
    count = 0
    for src in cfg["sources"]:
        root = os.path.join("repos", src["name"])
        for path in src["docs"]:
            full = os.path.join(root, path)
            target = os.path.join(dest, src["name"], path) if path != "." else os.path.join(dest, src["name"])
            if os.path.isfile(full):
                os.makedirs(os.path.dirname(target), exist_ok=True)
                shutil.copy2(full, target)
                count += 1
            elif os.path.isdir(full):
                shutil.copytree(full, target, dirs_exist_ok=True,
                                ignore=shutil.ignore_patterns(".git", "node_modules", "__pycache__"))
                count += sum(len(f) for _, _, f in os.walk(target))
    return count


def run_one(q, args, docs_dir):
    result = {"id": q["id"], "story": q.get("story"), "status": q["status"], "question": q["question"],
              "facts": q["facts"]}
    try:
        ans, cost_a = claude(q["question"], ANSWER_SYSTEM, ANSWER_SCHEMA, "Read,Grep,Glob", args.model, docs_dir)
        facts = "\n".join(f"- {f}" for f in q["facts"])
        prompt = f"Question: {q['question']}\n\nAnswer:\n{ans['answer']}\n\nFacts:\n{facts}"
        grade, cost_g = claude(prompt, GRADE_SYSTEM, GRADE_SCHEMA, "", args.grader_model, docs_dir)
    except (RuntimeError, subprocess.TimeoutExpired) as e:
        return {**result, "outcome": "error", "error": str(e)}
    verdicts = [f["verdict"] for f in grade["facts"]]
    if len(verdicts) != len(q["facts"]):
        return {**result, "outcome": "error", "error": "the grader did not judge every fact", **ans, "grade": grade["facts"]}
    outcome = ("wrong" if "contradicted" in verdicts
               else "correct" if all(v == "held" for v in verdicts) else "not found")
    return {**result, "outcome": outcome, "answer": ans["answer"], "found": ans["found"], "files": ans["files"],
            "grade": grade["facts"], "cost_usd": round(cost_a + cost_g, 4)}


def write_markdown(results, meta, path):
    order = ["wrong", "not found", "correct", "error"]
    counts = {o: sum(1 for r in results if r["outcome"] == o) for o in order}
    lines = [f"# Docs question set: {meta['date']}", "",
             f"{len(results)} questions, answered by {meta['model']} from {meta['docs_files']} docs files, "
             f"graded by {meta['grader_model']}. Cost: {meta['cost_usd']:.2f} USD.", "",
             "| Outcome | Questions |", "|---|---|"]
    lines += [f"| {o} | {counts[o]} |" for o in order if counts[o]]
    lines += ["", "| Question | Story | Outcome | Facts held | Files |", "|---|---|---|---|---|"]
    for r in sorted(results, key=lambda r: (order.index(r["outcome"]), r.get("story") or "", r["id"])):
        held = sum(1 for g in r.get("grade", []) if g["verdict"] == "held")
        files = ", ".join(f"`{f}`" for f in r.get("files", [])[:3])
        lines.append(f"| `{r['id']}` | {r.get('story') or ''} | {r['outcome']} | {held}/{len(r['facts'])} | {files} |")
    lines += ["", "## Details", ""]
    for r in results:
        if r["outcome"] == "correct":
            continue
        lines += [f"### `{r['id']}`: {r['outcome']}", "", r["question"], ""]
        if r["outcome"] == "error":
            lines += [f"Error: {r.get('error')}", ""]
            continue
        lines += ["Answer: " + " ".join(r["answer"].split()), ""]
        lines += [f"- {g['verdict']}: {g['fact']} ({g['why']})" for g in r["grade"]]
        lines.append("")
    open(path, "w").write("\n".join(lines))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("questions")
    p.add_argument("--include-proposed", action="store_true")
    p.add_argument("--ids", default="")
    p.add_argument("--story", default="")
    p.add_argument("--model", default="sonnet")
    p.add_argument("--grader-model", default="sonnet")
    p.add_argument("--jobs", type=int, default=4)
    args = p.parse_args()

    if not shutil.which("claude"):
        sys.exit("needs the claude CLI (Claude Code) on PATH")
    cfg = json.load(open("config.json"))
    questions = yaml.safe_load(open(args.questions))
    ids = {x.strip() for x in args.ids.split(",") if x.strip()}
    selected = [q for q in questions
                if (q.get("status") == "current" or args.include_proposed)
                and (not ids or q["id"] in ids) and (not args.story or q.get("story") == args.story)]
    if not selected:
        sys.exit("no questions selected (only `current` ones run without --include-proposed)")

    docs_dir = os.path.abspath("docs_only")
    n_files = copy_docs(cfg, docs_dir)
    print(f"{n_files} docs files from {len(cfg['sources'])} sources in docs_only/; {len(selected)} questions")
    with ThreadPoolExecutor(max_workers=args.jobs) as ex:
        results = list(ex.map(lambda q: run_one(q, args, docs_dir), selected))

    meta = {"date": date.today().isoformat(), "model": args.model, "grader_model": args.grader_model,
            "docs_files": n_files, "sources": [s["name"] for s in cfg["sources"]],
            "cost_usd": round(sum(r.get("cost_usd", 0) for r in results), 2)}
    json.dump({"meta": meta, "results": results}, open("questions_results.json", "w"), indent=2)
    write_markdown(results, meta, "questions_results.md")
    by = {o: sum(1 for r in results if r["outcome"] == o) for o in ("correct", "not found", "wrong", "error")}
    print("questions_results.md: " + ", ".join(f"{k}={v}" for k, v in by.items()) + f"; {meta['cost_usd']} USD")


if __name__ == "__main__":
    main()

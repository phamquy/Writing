#!/usr/bin/env python3
"""Generate the InterviewPrep GitBook space from the Python notebooks in CodingDSA.

Usage: python3 tools/notebooks_to_interviewprep.py /path/to/CodingDSA/data-structure-algorithm

The notebooks are the source of truth. This rewrites every page under InterviewPrep/,
plus its README.md and SUMMARY.md, so edit the notebooks and re-run it instead of
editing the generated pages.
"""
import datetime
import json
import os
import re
import sys

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "InterviewPrep")
CREATED = "2026-12-10"
MAX_OUTPUT_LINES = 40

# (group title, group folder, [(notebook, page file, title, icon)])
PAGES = [
    (None, "", [
        ("_Guide.ipynb", "practice-guide.md", "Coding Interview Data Structures Practice Guide", "map"),
    ]),
    ("Common patterns", "common-patterns", [
        ("alg/TwoPointers-SlidingWindows.ipynb", "two-pointers-and-sliding-window.md", "Two Pointers and Sliding Window", "hand-point-right"),
        ("alg/PrefixSum-DiffArray.ipynb", "prefix-sum-primer-what-when-patterns-and-problems.md", "Prefix Sum Primer: What, When, Patterns, and Problems", "sigma"),
        ("alg/MonotonicStack.ipynb", "monotonic-stack-and-queue-patterns.md", "Monotonic Stack & Queue Patterns", "layer-group"),
        ("alg/Backtracking.ipynb", "backtracking-algorithm-pattern-and-use-cases.md", "Backtracking: algorithm, pattern, and use cases", "algolia"),
        ("alg/DynamicProgramming.ipynb", "dynamic-programming-dp-concepts-patterns-and-use-cases.md", "Dynamic Programming (DP): concepts, patterns, and use cases", "magnifying-glass-arrows-rotate"),
    ]),
    ("Data structures", "data-structures", [
        ("ds/LinkedList.ipynb", "linked-list.md", "Linked List", "staylinked"),
        ("ds/BinaryTree.ipynb", "binary-tree.md", "Binary Tree", "tree"),
        ("ds/Tries.ipynb", "trie-prefix-tree.md", "Trie (Prefix Tree)", "spell-check"),
        ("ds/Graphs.ipynb", "graphs.md", "Graphs", "diagram-project"),
        ("ds/UnionFind.ipynb", "union-find-disjoint-set-union-dsu.md", "Union–Find (Disjoint Set Union, DSU)", "object-union"),
        ("ds/SegmentTree-FenwickTree.ipynb", "segment-tree-vs-fenwick-tree-binary-indexed-tree.md", "Segment Tree vs Fenwick Tree (Binary Indexed Tree)", "list-tree"),
        ("ds/IntervalTree-SweepLinePatterns.ipynb", "interval-tree-and-sweep-line-patterns.md", "Interval Tree and Sweep Line Patterns", "chart-simple-horizontal"),
    ]),
]

INLINE_MATH = re.compile(r"(?<![\$\\])\$(?!\$)(.+?)(?<![\$\\])\$(?!\$)")
HEADING = re.compile(r"^(#{1,6})\s+(.*)$")


def convert_markdown(text, state):
    """Normalize headings to a single H1 per page and turn $x$ into GitBook's $$x$$."""
    lines = []
    in_fence = False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            lines.append(line)
            continue
        if in_fence:
            lines.append(line)
            continue
        m = HEADING.match(line)
        if m:
            level = len(m.group(1))
            if level == 1:
                if not state["seen_h1"]:
                    state["seen_h1"] = True
                    continue  # the page title is written once, from PAGES
                state["shift"] = 1  # a second H1 becomes H2 and pushes what follows down
                level = 2
            else:
                level = min(6, level + state["shift"])
            line = "#" * level + " " + m.group(2).rstrip(":").rstrip() if level == 2 and m.group(2).endswith(":") else "#" * level + " " + m.group(2)
        else:
            line = INLINE_MATH.sub(r"$$\1$$", line)
        lines.append(line)
    return "\n".join(lines).strip("\n")


def cell_output(cell):
    chunks = []
    for out in cell.get("outputs", []):
        kind = out.get("output_type")
        if kind == "stream":
            chunks.append("".join(out.get("text", [])))
        elif kind == "execute_result":
            chunks.append("".join(out.get("data", {}).get("text/plain", [])))
        elif kind == "error":
            chunks.append(f"{out.get('ename')}: {out.get('evalue')}")
    text = "\n".join(c.rstrip("\n") for c in chunks if c.strip())
    lines = text.split("\n")
    if len(lines) > MAX_OUTPUT_LINES:
        lines = lines[:MAX_OUTPUT_LINES] + [f"... ({len(lines) - MAX_OUTPUT_LINES} more lines)"]
    return "\n".join(lines)


def convert(nb_path, title, icon, source_rel):
    nb = json.load(open(nb_path, encoding="utf-8"))
    state = {"seen_h1": False, "shift": 0}
    parts = []
    for cell in nb["cells"]:
        src = "".join(cell["source"])
        if not src.strip():
            continue
        if cell["cell_type"] == "markdown":
            md = convert_markdown(src, state)
            if md:
                parts.append(md)
        elif cell["cell_type"] == "code":
            if src.lstrip().startswith(("%%HTML", "%%html")):
                continue  # editor styling only
            parts.append("```python\n" + src.rstrip("\n") + "\n```")
            out = cell_output(cell)
            if out:
                parts.append("Output:\n\n```text\n" + out + "\n```")
    today = datetime.date.today().isoformat()
    front = "\n".join([
        "---",
        f"title: {json.dumps(title, ensure_ascii=False)}",
        "status: draft",
        f"created: {CREATED}",
        f"last_updated: {today}",
        f"icon: {icon}",
        f"source: CodingDSA/data-structure-algorithm/{source_rel}",
        "tags: [interview-prep, generated]",
        "---",
    ])
    return front + "\n\n# " + title + "\n\n" + "\n\n".join(parts) + "\n"


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    src_root = sys.argv[1]
    summary = ["# Table of contents", "", "* [Interview Prep](README.md)"]
    readme = [
        "# Interview Prep",
        "",
        "Working notes for coding interviews: reusable templates for the common algorithm patterns and from-scratch implementations of the data structures that keep coming up. Every page pairs a short explanation with runnable Python and its output.",
        "",
        "Start with the practice guide for what to prioritize, then use the pattern and data structure pages as references.",
    ]
    for group, folder, pages in PAGES:
        if group:
            summary += ["", f"## {group}", ""]
            readme += ["", f"## {group}", ""]
        else:
            readme.append("")
        for nb, fname, title, icon in pages:
            rel = os.path.join(folder, fname) if folder else fname
            dest = os.path.join(OUT, rel)
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            with open(dest, "w", encoding="utf-8") as fh:
                fh.write(convert(os.path.join(src_root, nb), title, icon, nb))
            summary.append(f"* [{title}]({rel})")
            readme.append(f"* [{title}]({rel})")
            print("wrote", rel)
    open(os.path.join(OUT, "SUMMARY.md"), "w", encoding="utf-8").write("\n".join(summary) + "\n")
    open(os.path.join(OUT, "README.md"), "w", encoding="utf-8").write("\n".join(readme) + "\n")


if __name__ == "__main__":
    main()

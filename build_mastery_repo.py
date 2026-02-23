from __future__ import annotations

import json
import re
import textwrap
from collections import defaultdict, deque
from pathlib import Path
from typing import Any
from urllib.parse import urldefrag, urljoin, urlparse, unquote

import requests
from bs4 import BeautifulSoup
from markdownify import markdownify as md
from pypdf import PdfReader

BASE_URL = "https://qccs.pages.dev/notes/csci-381-python/"
SITE_ROOT = "https://qccs.pages.dev"
ALLOWED_PATH_PREFIX = "/notes/csci-381-python/"
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
    )
}

OUT_DIR = Path("Mastery class 381")
PDF_DIR = OUT_DIR / "Source_PDFs"
PDF_TEXT_DIR = OUT_DIR / "Extracted_PDF_Text"
PROBLEM_SETS_DIR = OUT_DIR / "Problem_Sets"
CLASS_NOTES_DIR = OUT_DIR / "Class_Notes"
PRACTICE_DIR = OUT_DIR / "Practice"
REFERENCE_DIR = OUT_DIR / "Reference"
SOURCE_DATA_DIR = OUT_DIR / "Source_Data"

TOPIC_KEYWORDS = {
    "Functions and Parameter Passing": [
        "*args",
        "**kwargs",
        "positional",
        "keyword-only",
        "default argument",
        "function definition",
    ],
    "Closures and State": ["closure", "nonlocal", "compose", "counter"],
    "Mutation and References": ["mutable", "reference", "alias", "del ", "in place"],
    "List and Dict Comprehensions": ["comprehension", "list comprehension", "dictionary comprehension"],
    "Lambdas and Higher-Order Functions": ["lambda", "callback", "transform"],
    "Generators and Coroutines": ["generator", "yield", "send(", "coroutine"],
    "Decorators": ["decorator", "@wraps", "wrapper"],
    "Assignment Expressions (Walrus)": [":=", "walrus", "assignment expression"],
    "Formatting and Type Conversions": ["format(", "bool(", "int(", "floor division", "//"],
    "Slicing and Indexing": ["slice", "slicing", "index"],
    "Sorting and Key Functions": ["sorted(", "sort(", "key=lambda"],
    "Object-Oriented Programming": ["class", "object", "method", "oop"],
}

SET_SLUG_TO_DIR = {
    "midterm-problem-sets1": "Midterm_Problem_Sets_1",
    "midterm-problem-sets2": "Midterm_Problem_Sets_2",
    "midterm-problem-sets3": "Midterm_Problem_Sets_3",
    "midterm-problem-sets4": "Midterm_Problem_Sets_4",
    "final-problem-sets1": "Final_Problem_Sets_1",
    "final-problem-sets2": "Final_Problem_Sets_2",
}

SET_DISPLAY_NAME = {
    "Midterm_Problem_Sets_1": "Midterm Problem Set 1",
    "Midterm_Problem_Sets_2": "Midterm Problem Set 2",
    "Midterm_Problem_Sets_3": "Midterm Problem Set 3",
    "Midterm_Problem_Sets_4": "Midterm Problem Set 4",
    "Final_Problem_Sets_1": "Final Problem Set 1",
    "Final_Problem_Sets_2": "Final Problem Set 2",
}


def clean_text(value: str) -> str:
    value = value.replace("\r\n", "\n").replace("\r", "\n")
    value = re.sub(r"\n{3,}", "\n\n", value)
    return value.strip()


def slugify(value: str) -> str:
    v = re.sub(r"[`*_#]", "", value.lower())
    v = re.sub(r"[^a-z0-9]+", "-", v)
    return v.strip("-") or "item"


def normalize_url(url: str) -> str:
    return urldefrag(url).url


def discover_internal_urls(base_url: str) -> tuple[list[str], list[str], dict[str, str], str]:
    queue: deque[str] = deque([base_url])
    seen: set[str] = set()
    html_pages: list[str] = []
    pdf_links: list[str] = []
    page_html: dict[str, str] = {}

    robots_url = f"{SITE_ROOT}/robots.txt"
    robots_text = ""
    try:
        robots_resp = requests.get(robots_url, headers=HEADERS, timeout=25)
        if robots_resp.status_code == 200:
            robots_text = robots_resp.text
    except Exception:
        robots_text = ""

    while queue:
        current = normalize_url(queue.popleft())
        if current in seen:
            continue
        seen.add(current)

        try:
            resp = requests.get(current, headers=HEADERS, timeout=25)
        except Exception:
            continue

        if resp.status_code != 200:
            continue

        content_type = resp.headers.get("content-type", "").lower()
        if current.lower().endswith(".pdf") or "application/pdf" in content_type:
            pdf_links.append(current)
            continue

        if "text/html" not in content_type and not current.endswith("/") and not current.endswith(".html"):
            continue

        html_pages.append(current)
        page_html[current] = resp.text

        soup = BeautifulSoup(resp.text, "html.parser")
        for a_tag in soup.find_all("a", href=True):
            href = a_tag.get("href", "").strip()
            if not href:
                continue
            absolute = normalize_url(urljoin(current, href))
            parsed = urlparse(absolute)
            if parsed.netloc != "qccs.pages.dev":
                continue
            if not parsed.path.startswith(ALLOWED_PATH_PREFIX):
                continue
            if absolute not in seen:
                queue.append(absolute)

    return sorted(set(html_pages)), sorted(set(pdf_links)), page_html, robots_text


def html_main_to_markdown(html: str) -> tuple[str, list[str], str]:
    soup = BeautifulSoup(html, "html.parser")
    title_tag = soup.find("title")
    page_title = title_tag.get_text(" ", strip=True) if title_tag else "Untitled"

    main = soup.find("main") or soup.body or soup
    for tag in main.select("script, style, nav, footer"):
        tag.decompose()

    headings = [h.get_text(" ", strip=True) for h in main.find_all(re.compile(r"^h[1-4]$"))]
    markdown = md(str(main), heading_style="ATX", bullets="-")
    markdown = clean_text(markdown)
    return markdown, headings, page_title


def extract_code_blocks(markdown: str) -> list[str]:
    return [m.group(1).rstrip() for m in re.finditer(r"```(?:[A-Za-z0-9_+-]*)\n(.*?)```", markdown, re.S)]


def parse_problem_blocks(markdown: str) -> list[dict[str, Any]]:
    lines = markdown.splitlines()
    problem_starts: list[tuple[int, int, str]] = []
    pattern = re.compile(r"^\s*#{1,6}\s*\*{0,2}\s*Problem\s+(\d+)\s*:?\s*(.*?)\*{0,2}\s*$", re.I)

    for idx, line in enumerate(lines):
        m = pattern.match(line.strip())
        if m:
            number = int(m.group(1))
            title = m.group(2).strip() or f"Problem {number}"
            problem_starts.append((idx, number, title))

    problems: list[dict[str, Any]] = []
    for i, (start, number, title) in enumerate(problem_starts):
        end = problem_starts[i + 1][0] if i + 1 < len(problem_starts) else len(lines)
        block_lines = lines[start:end]
        body_lines = block_lines[1:]

        solution_idx = None
        for j, line in enumerate(body_lines):
            stripped = line.strip().lower().strip("* ")
            if stripped.startswith("solution"):
                solution_idx = j
                break

        if solution_idx is None:
            statement_lines = body_lines
            solution_lines = []
        else:
            statement_lines = body_lines[:solution_idx]
            solution_lines = body_lines[solution_idx + 1 :]

        statement_md = clean_text("\n".join(statement_lines))
        solution_md = clean_text("\n".join(solution_lines))

        problems.append(
            {
                "number": number,
                "title": title,
                "anchor": f"problem-{number}-{slugify(title)}",
                "statement_markdown": statement_md,
                "solution_markdown": solution_md,
                "raw_markdown": clean_text("\n".join(block_lines)),
                "code_blocks": extract_code_blocks(clean_text("\n".join(block_lines))),
            }
        )

    return problems


def infer_topics(text: str) -> list[str]:
    lowered = text.lower()
    matched = []
    for topic, keywords in TOPIC_KEYWORDS.items():
        if any(k.lower() in lowered for k in keywords):
            matched.append(topic)
    if not matched:
        matched = ["Core Python Fundamentals"]
    return matched


def infer_difficulty(problem: dict[str, Any]) -> str:
    text = (problem["statement_markdown"] + "\n" + problem["solution_markdown"]).lower()
    score = 1
    hard_markers = ["decorator", "generator", "coroutine", "closure", "positional-only", "keyword-only", "walrus"]
    medium_markers = ["lambda", "comprehension", "slice", "mutable", "reference", "sort", "dictionary"]
    score += sum(1 for h in hard_markers if h in text)
    score += 0.5 * sum(1 for m in medium_markers if m in text)

    if score >= 4:
        return "Hard"
    if score >= 2:
        return "Medium"
    return "Easy"


def line_explanation(code_line: str) -> str:
    stripped = code_line.strip()
    if stripped.startswith("def "):
        return "Defines the function interface and names the callable being tested."
    if stripped.startswith("return "):
        return "Returns the computed value directly to the caller."
    if stripped.startswith("for ") or stripped.startswith("while "):
        return "Iterates through data/state to build the final result step by step."
    if stripped.startswith("if ") or stripped.startswith("elif "):
        return "Branches on a condition to enforce the problem constraints."
    if "yield" in stripped:
        return "Yields a value lazily, preserving generator/coroutine state between calls."
    if "lambda" in stripped:
        return "Builds an inline function expression for transformation or filtering."
    if "nonlocal" in stripped:
        return "Binds to an outer-scope variable so closure state can be mutated."
    if stripped.startswith("print("):
        return "Displays the runtime output used for verification."
    return "Performs one of the required data/state transformations for this pattern."


def strategy_for_topics(topics: list[str]) -> str:
    top = topics[0]
    templates = {
        "Functions and Parameter Passing": "Validate the signature first (`/`, `*`, defaults), then trace each call argument-by-argument.",
        "Closures and State": "Identify captured variables, then trace how each nested function mutates or reads that state.",
        "Mutation and References": "Track object identity vs variable names; decide whether code mutates an object or rebinds a name.",
        "List and Dict Comprehensions": "Translate comprehension into explicit loop logic, then verify filter and transform order.",
        "Lambdas and Higher-Order Functions": "Write the equivalent named function mentally, then compress it back to a lambda.",
        "Generators and Coroutines": "Step through each `yield` boundary and track what value is produced vs what value is received via `send`.",
        "Decorators": "Expand the decorator manually to wrapper-call flow and confirm where the original function is invoked.",
        "Assignment Expressions (Walrus)": "Separate assignment-expression semantics from normal assignment statements and check expression context validity.",
        "Sorting and Key Functions": "Identify the comparison key, then verify whether sort is in-place (`.sort`) or returns a new list (`sorted`).",
        "Object-Oriented Programming": "Map class attributes, instance attributes, and method dispatch before tracing behavior.",
    }
    return templates.get(top, "Decompose the prompt into input, transformation, and output checks; then test with edge cases.")


def pattern_tag(topics: list[str]) -> str:
    tag_map = {
        "Functions and Parameter Passing": "function-signature",
        "Closures and State": "closure",
        "Mutation and References": "mutation-reference",
        "List and Dict Comprehensions": "comprehension",
        "Lambdas and Higher-Order Functions": "higher-order-functions",
        "Generators and Coroutines": "generators-coroutines",
        "Decorators": "decorator",
        "Assignment Expressions (Walrus)": "assignment-expression",
        "Formatting and Type Conversions": "type-conversion",
        "Slicing and Indexing": "slicing",
        "Sorting and Key Functions": "sorting-key",
        "Object-Oriented Programming": "oop",
    }
    return tag_map.get(topics[0], "python-fundamentals")


def build_variants(problem: dict[str, Any], topics: list[str]) -> list[str]:
    primary = topics[0]
    name = problem["title"]
    variants = {
        "Generators and Coroutines": [
            "Modify the generator so `send(None)` advances normally but `send('reset')` resets state.",
            "Add a stop condition and raise `StopIteration` after N yielded values.",
            "Wrap the generator with a decorator that logs every `next()` call count.",
        ],
        "Decorators": [
            "Rewrite the decorator to preserve arguments and return value while timing function execution.",
            "Create a decorator factory that logs only every k-th call.",
            "Stack two decorators and predict final output order.",
        ],
        "Functions and Parameter Passing": [
            "Given a new signature mixing `/` and `*`, classify valid and invalid calls.",
            "Refactor a function with mutable default arguments to avoid shared state.",
            "Write equivalent calls that pass the same values using different valid argument styles.",
        ],
        "Closures and State": [
            "Extend the closure with a `peek()` function that reads state without mutation.",
            "Add history size limits and define behavior when undo history is exhausted.",
            "Convert the closure pattern to an equivalent class implementation.",
        ],
    }
    return variants.get(
        primary,
        [
            f"Create a harder variant of '{name}' by adding one extra constraint and solve it.",
            f"Design an input edge case that can break a naive solution to '{name}'.",
            "Refactor the solution for readability while preserving behavior.",
        ],
    )


def safe_file_stem_from_url(url: str) -> str:
    raw = unquote(Path(urlparse(url).path).name)
    stem = Path(raw).stem
    stem = re.sub(r"[^A-Za-z0-9._-]+", "_", stem)
    return stem


def map_class_note_filename(pdf_url: str) -> tuple[str, str]:
    name = unquote(Path(urlparse(pdf_url).path).name).lower()
    if "a-taste-of-python-before-we-dive-in" in name:
        return "00_A_Taste_of_Python_Before_We_Dive_In.md", "A Taste of Python Before We Dive In"
    if "part-1" in name or "wintwer-2022-part-1" in name:
        return "01_Part_1.md", "Part 1"
    if "part-2" in name:
        return "02_Part_2.md", "Part 2"
    if "pages-55-to-74" in name or "part-3" in name:
        return "03_Part_3.md", "Part 3"
    if "part-4" in name:
        return "04_Part_4.md", "Part 4"
    if "part-5" in name:
        return "05_Part_5.md", "Part 5"
    if "part-6" in name:
        return "06_Part_6.md", "Part 6"
    if "part-7" in name or "generators" in name:
        return "07_Generators.md", "Generators"
    if "part-8" in name or "decorators" in name:
        return "08_Decorators.md", "Decorators"
    if "oop" in name:
        return "09_Intro_to_OOP.md", "Intro to OOP"
    return f"ZZ_{safe_file_stem_from_url(pdf_url)}.md", safe_file_stem_from_url(pdf_url).replace("_", " ").title()


def ensure_dirs() -> None:
    for path in [
        OUT_DIR,
        PDF_DIR,
        PDF_TEXT_DIR,
        PROBLEM_SETS_DIR,
        CLASS_NOTES_DIR,
        PRACTICE_DIR,
        REFERENCE_DIR,
        SOURCE_DATA_DIR,
    ]:
        path.mkdir(parents=True, exist_ok=True)
    for d in SET_DISPLAY_NAME:
        (PROBLEM_SETS_DIR / d).mkdir(parents=True, exist_ok=True)


def title_from_set_dir(set_dir: str) -> str:
    return SET_DISPLAY_NAME.get(set_dir, set_dir.replace("_", " "))


def main() -> None:
    ensure_dirs()

    html_urls, pdf_urls, html_content_map, robots_text = discover_internal_urls(BASE_URL)

    pages_data: list[dict[str, Any]] = []
    problem_sets: dict[str, dict[str, Any]] = {}
    all_problems: list[dict[str, Any]] = []

    for url in html_urls:
        html = html_content_map[url]
        markdown, headings, page_title = html_main_to_markdown(html)
        problems = parse_problem_blocks(markdown)
        slug = url.rstrip("/").split("/")[-1]
        set_dir = SET_SLUG_TO_DIR.get(slug)
        if set_dir:
            problem_sets[set_dir] = {
                "url": url,
                "slug": slug,
                "display_name": title_from_set_dir(set_dir),
                "markdown": markdown,
                "headings": headings,
                "problems": problems,
            }
            for p in problems:
                p_copy = dict(p)
                p_copy["set_dir"] = set_dir
                p_copy["set_display_name"] = title_from_set_dir(set_dir)
                p_copy["source_url"] = url
                p_copy["topics"] = infer_topics(p["raw_markdown"])
                all_problems.append(p_copy)

        pages_data.append(
            {
                "url": url,
                "title": page_title,
                "headings": headings,
                "markdown": markdown,
                "problem_count": len(problems),
            }
        )

    pdf_data: list[dict[str, Any]] = []
    for pdf_url in sorted(pdf_urls):
        filename = unquote(Path(urlparse(pdf_url).path).name)
        local_pdf_path = PDF_DIR / filename

        resp = requests.get(pdf_url, headers=HEADERS, timeout=45)
        if resp.status_code != 200:
            continue
        local_pdf_path.write_bytes(resp.content)

        extracted_parts = []
        try:
            reader = PdfReader(str(local_pdf_path))
            for idx, page in enumerate(reader.pages, start=1):
                page_text = page.extract_text() or ""
                page_text = clean_text(page_text)
                extracted_parts.append(f"## Page {idx}\n\n{page_text}" if page_text else f"## Page {idx}\n\n[No extractable text]")
        except Exception as exc:
            extracted_parts = [f"PDF text extraction failed: {exc}"]

        stem = safe_file_stem_from_url(pdf_url)
        extracted_md_path = PDF_TEXT_DIR / f"{stem}.md"
        extracted_md = "\n\n".join(extracted_parts).strip()
        extracted_md_path.write_text(
            f"# Extracted Text: {filename}\n\n- Source: {pdf_url}\n\n{extracted_md}\n",
            encoding="utf-8",
        )

        note_filename, note_title = map_class_note_filename(pdf_url)
        note_path = CLASS_NOTES_DIR / note_filename
        preview_lines = [ln.strip() for ln in extracted_md.splitlines() if ln.strip() and not ln.startswith("## Page")]
        preview = "\n".join(f"- {ln}" for ln in preview_lines[:25])
        topics = infer_topics((note_title + "\n" + "\n".join(preview_lines[:300])))

        note_path.write_text(
            textwrap.dedent(
                f"""
                # {note_title}

                - Source PDF: `../Source_PDFs/{filename}`
                - Extracted text: `../Extracted_PDF_Text/{stem}.md`
                - Suggested topics: {", ".join(topics)}

                ## Quick Study Notes
                {preview if preview else "- [No previewable text extracted]"}

                ## Exam-Focused Focus Points
                - Translate examples into small runnable snippets and test edge cases.
                - Identify where state changes happen (assignment, mutation, closures, generators).
                - Build one short summary per section in your own words before timed practice.
                """
            ).strip()
            + "\n",
            encoding="utf-8",
        )

        pdf_data.append(
            {
                "url": pdf_url,
                "filename": filename,
                "local_pdf": str(local_pdf_path),
                "extracted_markdown": str(extracted_md_path),
                "class_note_file": str(note_path),
                "topics": topics,
            }
        )

    # Build cross-reference maps.
    topic_to_problem_refs: dict[str, list[dict[str, str]]] = defaultdict(list)
    set_to_patterns: dict[str, set[str]] = defaultdict(set)

    for p in all_problems:
        for topic in p["topics"]:
            topic_to_problem_refs[topic].append(
                {
                    "set_dir": p["set_dir"],
                    "set_display_name": p["set_display_name"],
                    "problem_number": str(p["number"]),
                    "problem_title": p["title"],
                    "anchor": p["anchor"],
                }
            )
            set_to_patterns[p["set_dir"]].add(pattern_tag([topic]))

    topic_to_note_refs: dict[str, list[str]] = defaultdict(list)
    for pdf_item in pdf_data:
        note_rel = Path(pdf_item["class_note_file"]).name
        for topic in pdf_item["topics"]:
            topic_to_note_refs[topic].append(note_rel)

    # Write problem set files.
    for set_dir, set_payload in sorted(problem_sets.items()):
        set_root = PROBLEM_SETS_DIR / set_dir
        set_name = set_payload["display_name"]
        problems = sorted(set_payload["problems"], key=lambda x: x["number"])

        problems_md_parts = [
            f"# {set_name} - Problems",
            "",
            f"- Source page: {set_payload['url']}",
            "",
        ]
        for problem in problems:
            problems_md_parts.append(f"## Problem {problem['number']}: {problem['title']}")
            problems_md_parts.append("")
            problems_md_parts.append(problem["statement_markdown"] or "[No extracted statement text]")
            problems_md_parts.append("")
        (set_root / "01_Problems.md").write_text("\n".join(problems_md_parts).strip() + "\n", encoding="utf-8")

        deep_md_parts = [
            f"# {set_name} - Solutions with Deep Explanations",
            "",
            f"- Source page: {set_payload['url']}",
            "",
        ]

        for p in problems:
            p_topics = infer_topics(p["raw_markdown"])
            p_tag = pattern_tag(p_topics)
            difficulty = infer_difficulty(p)
            strategy = strategy_for_topics(p_topics)
            variants = build_variants(p, p_topics)

            related_problem_links = []
            for topic in p_topics:
                for ref in topic_to_problem_refs.get(topic, []):
                    if ref["set_dir"] == set_dir and ref["problem_number"] == str(p["number"]):
                        continue
                    rel = (
                        f"../{ref['set_dir']}/02_Solutions_with_Deep_Explanations.md"
                        f"#{ref['anchor']}"
                    )
                    related_problem_links.append(
                        f"- {ref['set_display_name']} Problem {ref['problem_number']}: {ref['problem_title']} ({rel})"
                    )
                    if len(related_problem_links) >= 3:
                        break
                if len(related_problem_links) >= 3:
                    break

            code_blocks = p["code_blocks"]
            walkthrough_lines = []
            if code_blocks:
                code_lines = [ln for ln in code_blocks[0].splitlines() if ln.strip()][:8]
                for ln in code_lines:
                    walkthrough_lines.append(f"- `{ln.strip()}` -> {line_explanation(ln)}")
            else:
                walkthrough_lines.append("- The provided solution is mostly conceptual text; trace the stated steps on a sample input.")

            deep_md_parts.append(f"## Problem {p['number']}: {p['title']}")
            deep_md_parts.append(f"<a id=\"{p['anchor']}\"></a>")
            deep_md_parts.append("")
            deep_md_parts.append("### 1) Plain-English Restatement")
            deep_md_parts.append(
                f"Solve `{p['title']}` by producing the required output behavior from the given input constraints."
            )
            deep_md_parts.append("")
            deep_md_parts.append("### 2) Tested Concepts and Difficulty")
            deep_md_parts.append(f"- Concepts: {', '.join(p_topics)}")
            deep_md_parts.append(f"- Difficulty: {difficulty}")
            deep_md_parts.append("")
            deep_md_parts.append("### 3) Reliable Strategy")
            deep_md_parts.append(f"- {strategy}")
            deep_md_parts.append("")
            deep_md_parts.append("### 4) Full Solution (Original + Optional Clean Variant)")
            deep_md_parts.append("#### Original Prompt")
            deep_md_parts.append(p["statement_markdown"] or "[No extracted statement text]")
            deep_md_parts.append("")
            deep_md_parts.append("#### Original Solution (as provided)")
            deep_md_parts.append(p["solution_markdown"] or "[No extracted solution text]")
            deep_md_parts.append("")
            deep_md_parts.append("#### TA Correction")
            deep_md_parts.append("- If output wording or edge handling is ambiguous, prioritize deterministic behavior and explicit tests.")
            deep_md_parts.append("")
            deep_md_parts.append("### 5) Step-by-Step Walkthrough")
            deep_md_parts.extend(walkthrough_lines)
            deep_md_parts.append("")
            deep_md_parts.append("### 6) Common Mistakes and Edge Cases")
            deep_md_parts.append("- Mixing mutation with reassignment and assuming they are equivalent.")
            deep_md_parts.append("- Forgetting inclusive/exclusive range boundaries.")
            deep_md_parts.append("- Not testing empty input, single-item input, and negative/zero values where applicable.")
            deep_md_parts.append("")
            deep_md_parts.append("### 7) Exam-Variant Practice")
            for idx, var in enumerate(variants, start=1):
                deep_md_parts.append(f"- Variant {idx}: {var}")
                deep_md_parts.append("  Outline: identify the core pattern first, then adapt only the changed constraint.")
            deep_md_parts.append("")
            deep_md_parts.append("### 8) Pattern Tag")
            deep_md_parts.append(f"- `{p_tag}`")
            deep_md_parts.append("")
            deep_md_parts.append("### Related Topics")
            for topic in p_topics:
                deep_md_parts.append(
                    f"- {topic} (`../../01_Master_Topic_Map.md#{slugify(topic)}`)"
                )
            deep_md_parts.append("")
            deep_md_parts.append("### Related Problems")
            if related_problem_links:
                deep_md_parts.extend(related_problem_links)
            else:
                deep_md_parts.append("- No related problems mapped yet.")
            deep_md_parts.append("")

        (set_root / "02_Solutions_with_Deep_Explanations.md").write_text(
            "\n".join(deep_md_parts).strip() + "\n", encoding="utf-8"
        )

        pattern_lines = [
            f"# {set_name} - Patterns and Templates",
            "",
            "## Patterns Seen",
        ]
        for tag in sorted(set_to_patterns.get(set_dir, {"python-fundamentals"})):
            pattern_lines.append(f"- `{tag}`")
        pattern_lines += [
            "",
            "## Reusable Templates",
            "",
            "```python",
            "# Signature-check template",
            "def check_signature_calls():",
            "    # 1) classify positional-only, positional-or-keyword, keyword-only",
            "    # 2) test a valid call",
            "    # 3) test one invalid call and explain why",
            "    pass",
            "```",
            "",
            "```python",
            "# Generator state template",
            "def make_gen():",
            "    state = 0",
            "    while True:",
            "        incoming = yield state",
            "        if incoming is not None:",
            "            state = incoming",
            "        else:",
            "            state += 1",
            "```",
        ]
        (set_root / "03_Patterns_and_Templates.md").write_text(
            "\n".join(pattern_lines).strip() + "\n", encoding="utf-8"
        )

        extra_lines = [
            f"# {set_name} - Extra Practice",
            "",
            "## Timed Drill Questions",
        ]
        for i in range(1, 9):
            extra_lines.append(
                f"- Drill {i}: Create a variant of one source problem and solve it in 8 minutes with 2 edge-case tests."
            )
        extra_lines += [
            "",
            "## Self-Check Rubric",
            "- Did you preserve required function signature and output format?",
            "- Did you test one normal case and one edge case?",
            "- Can you explain why your approach is correct in 2-3 sentences?",
        ]
        (set_root / "04_Extra_Practice.md").write_text(
            "\n".join(extra_lines).strip() + "\n", encoding="utf-8"
        )

    # Master topic map.
    all_topics = sorted(set(topic_to_problem_refs.keys()) | set(topic_to_note_refs.keys()))
    topic_map_lines = [
        "# Master Topic Map",
        "",
        "This map links each topic to class notes and problem references.",
        "",
    ]
    for topic in all_topics:
        topic_map_lines.append(f"## {topic}")
        topic_map_lines.append(f"<a id=\"{slugify(topic)}\"></a>")
        topic_map_lines.append("")
        note_refs = sorted(set(topic_to_note_refs.get(topic, [])))
        if note_refs:
            topic_map_lines.append("### Class Notes")
            for note in note_refs:
                topic_map_lines.append(f"- `Class_Notes/{note}`")
            topic_map_lines.append("")

        prob_refs = topic_to_problem_refs.get(topic, [])
        if prob_refs:
            topic_map_lines.append("### Problem Coverage")
            for ref in prob_refs:
                rel = (
                    f"Problem_Sets/{ref['set_dir']}/02_Solutions_with_Deep_Explanations.md"
                    f"#{ref['anchor']}"
                )
                topic_map_lines.append(
                    f"- {ref['set_display_name']} Problem {ref['problem_number']}: {ref['problem_title']} ({rel})"
                )
            topic_map_lines.append("")

    (OUT_DIR / "01_Master_Topic_Map.md").write_text("\n".join(topic_map_lines).strip() + "\n", encoding="utf-8")

    # Root docs.
    readme_lines = [
        "# CSCI 381 A+ Mastery Repository",
        "",
        "## Navigation",
        "- `01_Master_Topic_Map.md`",
        "- `02_Cheat_Sheet.md`",
        "- `03_Key_Definitions.md`",
        "- `04_Common_Mistakes_and_Traps.md`",
        "- `05_Exam_Approach_and_Time_Management.md`",
        "- `06_Spaced_Review_Plan.md`",
        "- `Problem_Sets/`",
        "- `Class_Notes/`",
        "- `Practice/`",
        "- `Reference/`",
        "- `Source_PDFs/`",
        "- `Extracted_PDF_Text/`",
        "",
        "## Source Scope",
        f"- Base URL: {BASE_URL}",
        f"- HTML pages crawled: {len(html_urls)}",
        f"- PDFs downloaded: {len(pdf_data)}",
        f"- Problems extracted: {len(all_problems)}",
        "",
        "## Method",
        "- Crawled all internal links under `/notes/csci-381-python/`.",
        "- Parsed review pages into structured problem records.",
        "- Downloaded linked class-note PDFs and extracted page-level text.",
        "- Generated cross-linked exam-focused study materials.",
    ]
    (OUT_DIR / "00_README.md").write_text("\n".join(readme_lines).strip() + "\n", encoding="utf-8")

    cheat_sheet = textwrap.dedent(
        """
        # Python Exam Cheat Sheet

        ## Function Signatures
        - Positional-only: parameters before `/`
        - Keyword-only: parameters after `*`
        - Mutable defaults: use `None`, then initialize inside function

        ## Core Patterns
        - Comprehension pattern: `[transform(x) for x in data if predicate(x)]`
        - Closure state pattern: outer variable + `nonlocal`
        - Decorator pattern: wrapper `(*args, **kwargs)` + `functools.wraps`
        - Generator pattern: `yield` values and preserve execution state

        ## Common Syntax Tests
        - `x = (a = 5)` is invalid; `x = (a := 5)` is valid
        - `print(a=7)` invalid; `print(a := 7)` valid

        ## Data Behavior
        - `list.sort()` mutates in place and returns `None`
        - `sorted(list_obj)` returns a new list
        - `//` floors toward negative infinity; `int()` truncates toward zero
        """
    ).strip()
    (OUT_DIR / "02_Cheat_Sheet.md").write_text(cheat_sheet + "\n", encoding="utf-8")

    key_defs_lines = [
        "# Key Definitions",
        "",
        "- Closure: a function that captures variables from its enclosing scope.",
        "- Decorator: a callable that takes a function and returns a wrapped function.",
        "- Generator: an iterator produced by a function using `yield`.",
        "- Coroutine: a generator-like function that can receive values via `send()`.",
        "- Positional-only parameter: can only be passed by position.",
        "- Keyword-only parameter: can only be passed by keyword.",
        "- Mutable default pitfall: default mutable object reused across calls.",
        "- Assignment expression: `:=`, assigns and returns value in expressions.",
        "- Stable strategy: inspect signature/state first, then test edge cases.",
    ]
    (OUT_DIR / "03_Key_Definitions.md").write_text("\n".join(key_defs_lines) + "\n", encoding="utf-8")

    mistakes_lines = [
        "# Common Mistakes and Traps",
        "",
        "- Passing positional-only args as keywords.",
        "- Forgetting that keyword-only args require explicit naming.",
        "- Assuming mutable default args reset each call.",
        "- Confusing reassignment (`a = ...`) with mutation (`a.append(...)`).",
        "- Misusing `=` where `:=` is required in expression context.",
        "- Assuming decorated generators run per `next()` call instead of per generator creation call.",
        "- Forgetting tuple trailing comma for one-element tuples: `(x,)`.",
        "- Off-by-one range errors in slicing and index loops.",
    ]
    (OUT_DIR / "04_Common_Mistakes_and_Traps.md").write_text("\n".join(mistakes_lines) + "\n", encoding="utf-8")

    exam_plan = textwrap.dedent(
        """
        # Exam Approach and Time Management

        ## 60-Minute Tactical Split
        - 0-5 min: scan all questions, mark easy/medium/hard.
        - 5-35 min: solve easy + medium first for guaranteed points.
        - 35-50 min: solve hard conceptual questions (decorators, generators, signature edge cases).
        - 50-60 min: syntax check, run mental dry-runs, verify edge cases.

        ## Per-Question Method
        - Step 1: classify pattern (`signature`, `closure`, `mutation`, `generator`, `decorator`).
        - Step 2: write minimal correct version first.
        - Step 3: test one normal and one edge input.
        - Step 4: clean formatting and output wording.

        ## Waxman-Style Trap Awareness
        - Look for subtle signature constraints (`/` and `*`).
        - Look for mutation vs rebinding traps.
        - Verify what is printed vs what is returned.
        """
    ).strip()
    (OUT_DIR / "05_Exam_Approach_and_Time_Management.md").write_text(exam_plan + "\n", encoding="utf-8")

    spaced = textwrap.dedent(
        """
        # Spaced Review Plan

        ## Day 1
        - Review `01_Master_Topic_Map.md` and all Midterm Set 1-2 solution files.
        - Do 8 timed drills from corresponding `04_Extra_Practice.md` files.

        ## Day 2
        - Review Midterm Set 3-4 and class notes on syntax pitfalls.
        - Build a personal error log from missed questions.

        ## Day 3
        - Review Final Set 1 (generators/decorators) + Final Set 2 (lambda/comprehensions).
        - Complete one mixed drill set from `Practice/02_Mixed_Exam_Drills.md`.

        ## Day 4
        - Run one full practice exam under strict timing from `Practice/03_Full_Practice_Exams.md`.
        - Patch weak topics using note links in `01_Master_Topic_Map.md`.
        """
    ).strip()
    (OUT_DIR / "06_Spaced_Review_Plan.md").write_text(spaced + "\n", encoding="utf-8")

    # Practice docs.
    qb_lines = ["# Question Bank by Topic", ""]
    for topic in all_topics:
        qb_lines.append(f"## {topic}")
        refs = topic_to_problem_refs.get(topic, [])
        if refs:
            for ref in refs:
                qb_lines.append(
                    f"- {ref['set_display_name']} Problem {ref['problem_number']}: {ref['problem_title']}"
                )
        else:
            qb_lines.append("- No mapped problems yet.")
        qb_lines.append("")
    (PRACTICE_DIR / "01_Question_Bank_By_Topic.md").write_text("\n".join(qb_lines).strip() + "\n", encoding="utf-8")

    mixed_drills = textwrap.dedent(
        """
        # Mixed Exam Drills

        ## Drill Set A (25 minutes)
        - One function-signature validity question.
        - One closure state-tracing question.
        - One mutation/reference reasoning question.
        - One lambda/comprehension coding question.

        ## Drill Set B (25 minutes)
        - One walrus syntax correctness question.
        - One generator/coroutine state question.
        - One decorator behavior output question.
        - One sorting/slicing coding question.

        ## Scoring
        - 2 points: correct output/behavior
        - 2 points: correct reasoning
        - 1 point: edge-case awareness
        """
    ).strip()
    (PRACTICE_DIR / "02_Mixed_Exam_Drills.md").write_text(mixed_drills + "\n", encoding="utf-8")

    full_exams = textwrap.dedent(
        """
        # Full Practice Exams

        ## Practice Exam 1 (90 min)
        - Section A: parameter passing and signature rules (3 questions)
        - Section B: closures, mutation, and references (3 questions)
        - Section C: generators and decorators (2 questions)
        - Section D: lambdas/comprehensions and transformations (2 questions)

        ## Practice Exam 2 (90 min)
        - Section A: syntax validity and walrus operator (2 questions)
        - Section B: list/dict operations and sorting (3 questions)
        - Section C: callback and higher-order functions (2 questions)
        - Section D: mixed free-response debugging (3 questions)

        ## Grading Rubric
        - Correctness 70%
        - Clarity of reasoning 20%
        - Edge-case handling 10%
        """
    ).strip()
    (PRACTICE_DIR / "03_Full_Practice_Exams.md").write_text(full_exams + "\n", encoding="utf-8")

    # Reference docs.
    glossary_lines = ["# Glossary", ""]
    for topic in all_topics:
        glossary_lines.append(f"- **{topic}**: See `../01_Master_Topic_Map.md#{slugify(topic)}` for linked notes and problems.")
    (REFERENCE_DIR / "Glossary.md").write_text("\n".join(glossary_lines) + "\n", encoding="utf-8")

    templates_ref = textwrap.dedent(
        """
        # Patterns and Code Templates

        ## Closure Template
        ```python
        def make_stateful(start=0):
            state = start
            def update(delta=1):
                nonlocal state
                state += delta
                return state
            return update
        ```

        ## Decorator Template
        ```python
        from functools import wraps

        def log_calls(func):
            count = 0
            @wraps(func)
            def wrapper(*args, **kwargs):
                nonlocal count
                count += 1
                return func(*args, **kwargs)
            return wrapper
        ```

        ## Generator Reset Template
        ```python
        def resettable_counter():
            i = 0
            while True:
                signal = yield i
                if signal is not None:
                    i = 0
                else:
                    i += 1
        ```
        """
    ).strip()
    (REFERENCE_DIR / "Patterns_and_Code_Templates.md").write_text(templates_ref + "\n", encoding="utf-8")

    if_x_lines = [
        "# If You See X, Do Y",
        "",
        "- If you see `/` or `*` in a function signature, classify parameter kinds before evaluating calls.",
        "- If you see mutable defaults (`[]`, `{}`), replace with `None` + internal initialization.",
        "- If you see `yield`, trace state across calls instead of treating it like a normal return.",
        "- If you see decorators, expand to wrapper flow and identify where original function is called.",
        "- If you see aliasing (`b = a`), check whether later code mutates object or rebinds name.",
        "- If you see a lambda requirement, first write full `def`, then compress safely.",
        "- If you see format/convert pitfalls, test with negative values and empty values.",
    ]
    (REFERENCE_DIR / "If_you_see_X_do_Y.md").write_text("\n".join(if_x_lines) + "\n", encoding="utf-8")

    # Intermediate JSON.
    intermediate = {
        "base_url": BASE_URL,
        "robots_txt": robots_text,
        "html_pages": pages_data,
        "pdfs": pdf_data,
        "problem_sets": problem_sets,
        "total_html_pages": len(html_urls),
        "total_pdfs": len(pdf_data),
        "total_problems": len(all_problems),
    }
    (SOURCE_DATA_DIR / "intermediate.json").write_text(
        json.dumps(intermediate, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    # Build manifest for quick verification.
    manifest_files = sorted(str(p.relative_to(OUT_DIR)) for p in OUT_DIR.rglob("*") if p.is_file())
    (OUT_DIR / "Source_Data" / "manifest.txt").write_text("\n".join(manifest_files) + "\n", encoding="utf-8")

    print(f"TOTAL_HTML_PAGES={len(html_urls)}")
    print(f"TOTAL_PDFS={len(pdf_data)}")
    print(f"TOTAL_PROBLEMS={len(all_problems)}")
    print("OUTPUT_ROOT=Mastery class 381/")


if __name__ == "__main__":
    main()

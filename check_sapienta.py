#!/usr/bin/env python3
"""check_sapienta.py — the gate for this record.

Every cell grades something in the tree, and every offline cell has a mutation in MUTANTS that breaks
exactly that thing. `--selftest` copies the six files into a temporary directory outside the record,
applies one mutation to the copy, and requires the named finding, so a cell that stops working is
caught here rather than after a publication. The bars are read out of the record and not typed here:
the writer commits, the line numbers, the digests, the byte counts and the route paths are parsed from
README.md and STATUS.md, so a figure that moves in the record moves the bar with it instead of leaving
a stale literal in this file.

Modes
  python3 check_sapienta.py                  offline cells
  python3 check_sapienta.py --estate DIR     re-derive the writer commits and read the quoted lines
  python3 check_sapienta.py --source FILE    read the local base-20 paper HTML at its named line
  python3 check_sapienta.py --card FILE      read the local thermics card build at its named lines
  python3 check_sapienta.py --net            re-read the two Hub routes; fetched bytes stay in memory
  python3 check_sapienta.py --manifest       print the path, byte length and sha256 of every file
  python3 check_sapienta.py --selftest       mutate a copy and require each cell's named finding
  python3 check_sapienta.py --strict         a named skip becomes a failure
  python3 check_sapienta.py --root DIR       grade a directory other than this one

Cells
  FILES ROWS LABELS UNEARNED EARN COUNTS HAVEN QUOTES DATES CITATION LICENSE BOUNDARY PROSE
  grade the tree as one artefact, offline.
  PINS CARD NET grade a checkout or a route the record names, and print a named skip when the input is
  absent rather than passing silently.

Exclusions are named, not silent. BOUNDARY and PROSE scan the five prose files and do not scan this
file, because this file carries the patterns and the banned words as literals; the manifest prints
that exclusion with every run.
"""
import datetime
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = ["README.md", "CONDITION.md", "STATUS.md"]
OTHER = ["CITATION.bib", "LICENSE"]
CHECKER = "check_sapienta.py"
FILES = DOCS + OTHER + [CHECKER]
SCANNED = DOCS + OTHER
DIR_EXCLUDE = {".git", "__pycache__"}

LABELS = ("declared", "implemented", "graded", "hypothesis")
COND_ROWS = ("SH-1", "SH-2", "SH-3", "SH-4", "B-1")
CELLS = ("FILES", "ROWS", "LABELS", "UNEARNED", "EARN", "COUNTS", "HAVEN", "QUOTES", "PINS",
         "DATES", "CITATION", "LICENSE", "BOUNDARY", "PROSE", "CARD", "NET")
MODES = ("--estate", "--source", "--card", "--net", "--manifest")

COND_HEADER = "| | Condition | What a failure looks like | Status |"
STATUS_HEADER = "| Row | Claim | Status | Date read | Read or source | What moves it |"
ENTITY_HEADER = "| entity | designated | location revelation | activity revelation | character |"
INVENTORY_HEADER = "| file | what it is |"
SOURCES_HEADER = "| route | file | lines | writer commit | what it carries |"

HAVEN_MARKERS = ("planetary mesh", "infrastructure", "mesh")
DIFFERENCE_MARKERS = ("two different things", "differ by three letters")

BANNED_CASE_SENSITIVE = ("arm", "arms", "leg", "legs", "backbone", "muscle", "head", "tooth", "teeth",
                         "bed", "sits")
BANNED_PHRASES = ("hand off", "tighten", "wire up", "ballpark", "kill two birds", "rests on")
COMMAND_LITERAL = "git rev-list"

PRIVACY_PATTERNS = (
    ("coordinate pair", re.compile(r"[+-]?\b\d{1,3}\.\d{4,}\s*,\s*[+-]?\b\d{1,3}\.\d{4,}\b")),
    ("degree mark", re.compile(r"\d+(?:\.\d+)?\s*°\s*[NSWE]\b")),
    ("telephone number", re.compile(r"\+\d{1,3}[\s.-]?\(?\d{2,4}\)?[\s.-]?\d{3,4}[\s.-]?\d{3,4}")),
    ("telephone number, bare", re.compile(r"\b\d{3}[-.]\d{3}[-.]\d{4}\b")),
    ("street address", re.compile(
        r"\b\d{2,5}\s+[A-Z][a-z]+\s+(?:Street|St\.|Avenue|Ave\.|Road|Rd\.|Lane|Boulevard|Way)\b")),
)
OFFERING_PATTERNS = (
    ("currency value", re.compile(r"[$€]\s*\d|\d[\d,.]*\s*(?:USD|EUR|GBP)\b")),
    ("recurring price", re.compile(r"\b\d+\s*(?:per month|per year|a month|a year)\b")),
    ("offer", re.compile(r"\b(?:buy now|subscribe|free trial|% off|discount)\b", re.IGNORECASE)),
)
NET_TIMEOUT = 30
ORCID_RE = re.compile(r"\b\d{4}-\d{4}-\d{4}-[\dX]{4}\b")


# ---------------------------------------------------------------- parsing helpers

def read(root, name):
    with open(os.path.join(root, name), encoding="utf-8") as fh:
        return fh.read()


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def section(text, prefix):
    """Lines of the heading whose text starts with prefix, up to the next heading of the same level."""
    lines = text.split("\n")
    start = None
    level = None
    for i, line in enumerate(lines):
        m = re.match(r"^(#{2,4})\s+(.*)$", line)
        if m and m.group(2).startswith(prefix):
            start, level = i, len(m.group(1))
            break
    if start is None:
        return None
    out = []
    for line in lines[start + 1:]:
        m = re.match(r"^(#{2,4})\s+", line)
        if m and len(m.group(1)) <= level:
            break
        out.append(line)
    return out


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def tables(lines):
    """Yield (header_cells, body_rows) for each contiguous markdown table in lines."""
    i, n = 0, len(lines)
    while i < n:
        if lines[i].startswith("|") and i + 1 < n and re.match(r"^\|[\s:|-]+\|$", lines[i + 1]):
            header = cells(lines[i])
            body = []
            j = i + 2
            while j < n and lines[j].startswith("|"):
                body.append(cells(lines[j]))
                j += 1
            yield header, body
            i = j
        else:
            i += 1


def strip_ticks(value):
    return value.strip().strip("`").strip()


def first_word(value):
    parts = value.split(",")[0].split()
    return parts[0].strip("`").strip() if parts else ""


def hexes(text, width):
    return set(re.findall(r"\b[0-9a-f]{%d}\b" % width, text))


def prefixes(text):
    return set(re.findall(r"\b([0-9a-f]{8})…", text))


def blockquote_items(sec_lines):
    """Contiguous runs of `>` lines, as lists of their non-empty stripped items."""
    groups, current = [], []
    for line in sec_lines:
        if line.startswith(">"):
            item = line[1:].strip()
            if item:
                current.append(item)
        else:
            if current:
                groups.append(current)
                current = []
    if current:
        groups.append(current)
    return groups


def readme_section(root, prefix):
    return section(read(root, "README.md"), prefix) or []


def condition_rows(root):
    out = []
    for header, body in tables(readme_section(root, "3.")):
        if header == cells(COND_HEADER):
            out.extend(body)
    return out


def status_rows(root):
    out = []
    for header, body in tables(read(root, "STATUS.md").split("\n")):
        if header == cells(STATUS_HEADER):
            out.extend(body)
    return out


# ---------------------------------------------------------------- estate and route reads

def estate_checkout(estate, route):
    name = route.split("/", 1)[1]
    for cand in (name + "-repo", name):
        path = os.path.join(estate, cand)
        if os.path.isdir(os.path.join(path, ".git")):
            return path
    return None


def git(checkout, *args):
    proc = subprocess.run(["git", "-c", "safe.directory=*"] + list(args),
                          cwd=checkout, capture_output=True, text=True)
    return proc.returncode, proc.stdout, proc.stderr


def derive_writer(checkout, path):
    rc, out, err = git(checkout, "rev-list", "-1", "HEAD", "--", path)
    return out.strip() if rc == 0 and out.strip() else None


def show_at(checkout, commit, path):
    rc, out, err = git(checkout, "show", "%s:%s" % (commit, path))
    return out.split("\n") if rc == 0 else None


# ---------------------------------------------------------------- the cells

def cell_files(root):
    inv = None
    for header, body in tables(readme_section(root, "11.")):
        if header == cells(INVENTORY_HEADER):
            inv = [strip_ticks(r[0]) for r in body]
    if inv is None:
        return ["FILES: README.md §11 carries no inventory table with the header %s" % INVENTORY_HEADER]
    on_disk = sorted(f for f in os.listdir(root)
                     if f not in DIR_EXCLUDE and os.path.isfile(os.path.join(root, f)))
    out = []
    missing = [f for f in inv if f not in on_disk]
    unnamed = [f for f in on_disk if f not in inv]
    if missing:
        out.append("FILES: §11 names %s, which is not in the directory" % ", ".join(missing))
    if unnamed:
        out.append("FILES: the directory carries %s, which §11 does not name" % ", ".join(unnamed))
    for f in inv:
        path = os.path.join(root, f)
        if os.path.isfile(path) and os.path.getsize(path) == 0:
            out.append("FILES: %s is empty" % f)
    return out


def cell_rows(root):
    out = []
    ids = [strip_ticks(r[0]) for r in condition_rows(root)]
    if sorted(ids) != sorted(COND_ROWS):
        out.append("ROWS: README.md §3 carries %s, not %s" % (ids or "no table", list(COND_ROWS)))
    cond_ids = re.findall(r"^##\s+\d+\.\s+([A-Z]+-\d+)\s+—", read(root, "CONDITION.md"), re.MULTILINE)
    if cond_ids != list(COND_ROWS):
        out.append("ROWS: CONDITION.md numbers %s in order, expected %s" % (cond_ids or "none", list(COND_ROWS)))
    stray = set()
    for name in SCANNED:
        stray |= set(re.findall(r"\b(?:SH|B)-\d+\b", read(root, name)))
    if stray != set(COND_ROWS):
        out.append("ROWS: the record carries condition ids %s, outside %s" % (sorted(stray), list(COND_ROWS)))
    return out


def cell_labels(root):
    out = []
    for row in condition_rows(root):
        label = first_word(row[-1])
        if label not in LABELS:
            out.append("LABELS: README.md §3 row %s carries the status `%s`, which is not one of the four"
                       % (row[0], label))
    for row in status_rows(root):
        label = first_word(row[2])
        if label not in LABELS:
            out.append("LABELS: STATUS.md row %s carries the status `%s`, which is not one of the four"
                       % (row[0], label))
    readme = read(root, "README.md")
    for label in LABELS:
        if "`%s`" % label not in readme:
            out.append("LABELS: README.md does not define the label `%s` it says it reuses" % label)
    return out


def cell_unearned(root):
    out = []
    for row in condition_rows(root):
        label = first_word(row[-1])
        if label == "implemented":
            out.append("UNEARNED: README.md §3 row %s claims `implemented` and this repository publishes "
                       "no mechanism" % row[0])
        if label == "graded":
            out.append("UNEARNED: README.md §3 row %s claims `graded` and no instrument reads a governance "
                       "position" % row[0])
    for row in status_rows(root):
        label = first_word(row[2])
        if label == "implemented":
            out.append("UNEARNED: STATUS.md row %s claims `implemented`" % row[0])
        if row[0] in COND_ROWS and label == "graded":
            out.append("UNEARNED: STATUS.md condition row %s claims `graded`" % row[0])
    cond = re.sub(r"\s+", " ", read(root, "CONDITION.md"))
    if "No row in this file is `implemented` or `graded`" not in cond:
        out.append("UNEARNED: CONDITION.md no longer states that no row here carries either label")
    return out


def cell_earn(root):
    out = []
    for row in status_rows(root):
        if first_word(row[2]) != "graded":
            continue
        source = row[4]
        cell = re.search(r"\bcell ([A-Z]+)\b", source)
        if not any(m in source for m in MODES) and not (cell and cell.group(1) in CELLS):
            out.append("EARN: STATUS.md row %s is labelled `graded` and names neither a mode nor a cell "
                       "this checker implements" % row[0])
    return out


def cell_counts(root):
    out = []
    status_tables = [(h, b) for h, b in tables(read(root, "STATUS.md").split("\n"))
                     if h == cells(STATUS_HEADER)]
    derived_status = (sum(len(b) for _, b in status_tables), len(status_tables))
    m = re.search(r"^(\d+)\s+rows in\s+(\d+)\s+tables\.", read(root, "STATUS.md"), re.MULTILINE)
    if not m:
        out.append("COUNTS: STATUS.md states no row count in the form `N rows in M tables.`")
    elif (int(m.group(1)), int(m.group(2))) != derived_status:
        out.append("COUNTS: STATUS.md states %s and its tables carry %s"
                   % ((int(m.group(1)), int(m.group(2))), derived_status))
    entity = 0
    for header, body in tables(readme_section(root, "7.")):
        if header == cells(ENTITY_HEADER):
            entity += len(body)
    m2 = re.search(r"^(\d+)\s+rows at designation", read(root, "README.md"), re.MULTILINE)
    if not m2:
        out.append("COUNTS: README.md §7 states no register count in the form `N rows at designation`")
    elif int(m2.group(1)) != entity:
        out.append("COUNTS: README.md §7 states %s register rows and its tables carry %s"
                   % (int(m2.group(1)), entity))
    return out


def cell_haven(root):
    out = []
    for name in SCANNED:
        text = read(root, name)
        pos = 0
        for para in text.split("\n\n"):
            lines = para.split("\n")
            if "Senton Haven" in para and not any(l.startswith(">") for l in lines) \
                    and not any(marker in para for marker in HAVEN_MARKERS):
                out.append("HAVEN: %s line %d uses Senton Haven with no mesh marker in its paragraph"
                           % (name, text[:pos].count("\n") + 1))
            pos += len(para) + 2
    text = "\n".join(readme_section(root, "2."))
    if "Senton Haven" not in text or "Sapienta Haven" not in text:
        out.append("HAVEN: README.md §2 does not carry both names")
    if not any(marker in text for marker in DIFFERENCE_MARKERS):
        out.append("HAVEN: README.md §2 states no difference between the two names")
    return out


def cell_quotes(root, ctx):
    out = []
    readme = read(root, "README.md")
    for tag in ("2.", "5."):
        for group in blockquote_items(readme_section(root, tag)):
            for item in group:
                if not item.endswith((".", "|", ":", ";")):
                    out.append("QUOTES: README.md §%s carries a wrapped quotation ending `%s`"
                               % (tag, item[-24:]))
    mesh = [i for g in blockquote_items(readme_section(root, "2.")) for i in g if "Senton Haven" in i]
    row = [i for g in blockquote_items(readme_section(root, "5.")) for i in g if i.startswith("| Septon |")]
    m = re.search(r"Read at line (\d+) of", readme)
    if ctx.get("source") and mesh and m:
        want = int(m.group(1))
        with open(ctx["source"], encoding="utf-8") as fh:
            src = fh.read().split("\n")
        if want > len(src):
            out.append("QUOTES: README.md §2 names line %d and the source file has %d lines" % (want, len(src)))
        elif src[want - 1] != "<p>%s</p>" % mesh[0]:
            out.append("QUOTES: the mesh sentence is not the whole of line %d of %s"
                       % (want, os.path.basename(ctx["source"])))
    if ctx.get("estate") and row:
        checkout = estate_checkout(ctx["estate"], "aevov/thermics")
        m5 = re.search(r"`TAXONOMY\.md` line (\d+)", readme)
        if not checkout:
            out.append("QUOTES: no checkout of aevov/thermics under %s" % ctx["estate"])
        elif not m5:
            out.append("QUOTES: README.md §5 names no line number for TAXONOMY.md")
        else:
            commit = derive_writer(checkout, "TAXONOMY.md")
            lines = show_at(checkout, commit, "TAXONOMY.md") if commit else None
            want = int(m5.group(1))
            if lines is None:
                out.append("QUOTES: TAXONOMY.md could not be read at %s" % (commit or "no commit"))
            elif want > len(lines):
                out.append("QUOTES: README.md §5 names line %d and TAXONOMY.md has %d lines" % (want, len(lines)))
            elif lines[want - 1] != row[0]:
                out.append("QUOTES: the Septon row quoted in README.md §5 is not line %d of TAXONOMY.md at %s"
                           % (want, (commit or "?")[:12]))
    out.extend(pdf_quotes(root, ctx))
    return out


def pdf_quotes(root, ctx):
    out = []
    if not ctx.get("estate"):
        return out
    sec5 = readme_section(root, "5.")
    text = re.sub(r"\s+", " ", "\n".join(sec5))
    m = re.search(r"lines (\d+) to (\d+) of a text extraction", text)
    quoted = [i for g in blockquote_items(sec5) for i in g if not i.startswith("|")]
    if not m or not quoted:
        return out
    checkout = estate_checkout(ctx["estate"], "aevov/auf-papers")
    if not checkout:
        out.append("QUOTES: no checkout of aevov/auf-papers under %s" % ctx["estate"])
        return out
    rel = [strip_ticks(r[1]) for h, b in tables(readme_section(root, "10."))
           if h == cells(SOURCES_HEADER) for r in b if r[0].startswith("`aevov/auf-papers`")]
    if not rel or not os.path.isfile(os.path.join(checkout, rel[0])):
        out.append("QUOTES: the laws PDF named in README.md §10 is not in the auf-papers checkout")
        return out
    if subprocess.call(["which", "pdftotext"], stdout=subprocess.DEVNULL,
                       stderr=subprocess.DEVNULL) != 0:
        out.append("QUOTES: pdftotext is absent, so the extraction lines %s to %s are not read"
                   % (m.group(1), m.group(2)))
        return out
    proc = subprocess.run(["pdftotext", os.path.join(checkout, rel[0]), "-"],
                          capture_output=True, text=True, timeout=120)
    lines = proc.stdout.split("\n")
    lo, hi = int(m.group(1)), int(m.group(2))
    window = re.sub(r"\s+", " ", "\n".join(lines[lo - 1:hi]))
    for item in quoted:
        if re.sub(r"\s+", " ", item).strip() not in window:
            out.append("QUOTES: the sentence `%s…` is not within lines %d to %d of the extraction"
                       % (item[:40], lo, hi))
    return out


def cell_pins(root, ctx):
    out = []
    if not ctx.get("estate"):
        return out
    estate = ctx["estate"]
    for header, body in tables(readme_section(root, "10.")):
        if header != cells(SOURCES_HEADER):
            continue
        for row in body:
            route, path, commit = strip_ticks(row[0]), strip_ticks(row[1]), strip_ticks(row[3])
            if not re.fullmatch(r"[0-9a-f]{40}", commit):
                continue
            checkout = estate_checkout(estate, route)
            if not checkout:
                out.append("PINS: no checkout of %s under %s, so %s is not re-derived"
                           % (route, estate, path))
                continue
            derived = derive_writer(checkout, path)
            if derived is None:
                out.append("PINS: `git rev-list -1 HEAD -- %s` in %s returned nothing"
                           % (path, os.path.basename(checkout)))
            elif derived != commit:
                out.append("PINS: README.md §10 pins %s at %s and its writer commit is %s"
                           % (path, commit[:12], derived[:12]))
    checkout = estate_checkout(estate, "aevov/thermics")
    if checkout:
        rc, out_text, err = git(checkout, "status", "--porcelain", "--", "TAXONOMY.md")
        if rc == 0 and out_text.strip():
            out.append("PINS: TAXONOMY.md carries an uncommitted edit, which README.md §5 part 2 forbids: %s"
                       % out_text.strip().split("\n")[0][:80])
    return out


def mask_mutants(text):
    # The mutant table carries the invalid dates its mutants insert as literals; scanning
    # the checker's own text would read them as dates this record states.
    start = text.find("\nMUTANTS = (\n")
    if start < 0:
        return text
    start += 1
    end = text.find("\n)\n", start)
    if end < 0:
        return text
    return text[:start] + "".join("\n" if c == "\n" else " " for c in text[start:end]) + text[end:]


def cell_dates(root):
    out = []
    today = datetime.date.today()
    for name in SCANNED + [CHECKER]:
        text = read(root, name)
        if name == CHECKER:
            text = mask_mutants(text)
        for stamp in re.findall(r"\b(\d{4}-\d{2}-\d{2})\b", text):
            try:
                day = datetime.date.fromisoformat(stamp)
            except ValueError:
                out.append("DATES: %s carries the date %s, which does not exist" % (name, stamp))
                continue
            if day > today:
                out.append("DATES: %s carries %s, which is after the read date %s" % (name, stamp, today))
        for stamp in re.findall(r"\b(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\b", text):
            try:
                datetime.datetime.strptime(stamp, "%Y-%m-%dT%H:%M:%SZ")
            except ValueError:
                out.append("DATES: %s carries the timestamp %s, which does not parse" % (name, stamp))
    for row in status_rows(root):
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}(T\d{2}:\d{2}:\d{2}Z)?", row[3]):
            out.append("DATES: STATUS.md row %s carries the date `%s`" % (row[0], row[3]))
        if not row[4].strip():
            out.append("DATES: STATUS.md row %s carries no read or source" % row[0])
    return out


def bib_entries(text):
    out = {}
    for m in re.finditer(r"@misc\{([^,]+),(.*?)\n\}", text, re.DOTALL):
        out[m.group(1).strip()] = m.group(2)
    return out


def bib_field(body, name):
    start = re.search(r"^[ \t]*%s[ \t]*=[ \t]*\{" % name, body, re.MULTILINE)
    if not start:
        return None
    i = start.end()
    depth = 1
    while i < len(body):
        if body[i] == "{":
            depth += 1
        elif body[i] == "}":
            depth -= 1
            if depth == 0:
                break
        i += 1
    if depth:
        return None
    return re.sub(r"\s+", " ", body[start.end():i].replace("{,}", ",")).strip()


def cell_citation(root):
    out = []
    bib = read(root, "CITATION.bib")
    entries = bib_entries(bib)
    own = "afolabi2026sapientahaven"
    if own not in entries:
        return ["CITATION: CITATION.bib carries no entry with the key %s" % own]
    body = entries[own]
    for field in ("title", "author", "howpublished", "year", "version", "date", "publisher", "orcid",
                  "license", "note"):
        if bib_field(body, field) is None:
            out.append("CITATION: the record's entry carries no %s field" % field)
    readme = read(root, "README.md")
    license_text = read(root, "LICENSE")
    orcid_doc = ORCID_RE.search(readme)
    orcid_bib = bib_field(body, "orcid")
    if orcid_doc and orcid_bib and orcid_doc.group(0) != orcid_bib:
        out.append("CITATION: the entry's orcid %s is not the ORCID README.md states, %s"
                   % (orcid_bib, orcid_doc.group(0)))
    if orcid_bib and not orcid_doc:
        out.append("CITATION: README.md states no ORCID for the entry to match")
    if bib_field(body, "publisher") and bib_field(body, "publisher") not in readme:
        out.append("CITATION: the entry's publisher %s is not the string README.md states"
                   % bib_field(body, "publisher"))
    if bib_field(body, "author") and "Babatope Afolabi" not in readme:
        out.append("CITATION: README.md states no author name for the entry to match")
    if bib_field(body, "title") and "Sapienta Haven" not in readme.split("\n")[0]:
        out.append("CITATION: the entry's title carries Sapienta Haven and README.md's first line does not")
    if bib_field(body, "license") and bib_field(body, "license") not in license_text:
        out.append("CITATION: the entry's licence %s is not the licence LICENSE states"
                   % bib_field(body, "license"))
    if bib_field(body, "howpublished") and "github.com/aevov/sapienta-haven" not in bib_field(body, "howpublished"):
        out.append("CITATION: the entry's route is not github.com/aevov/sapienta-haven")
    if bib_field(body, "date"):
        long_form = re.search(r"Designated by me on (\d+) (January|February|March|April|May|June|July|August|"
                              r"September|October|November|December) (\d{4})", readme)
        months = ("January", "February", "March", "April", "May", "June", "July", "August", "September",
                  "October", "November", "December")
        iso = None
        if long_form:
            iso = "%04d-%02d-%02d" % (int(long_form.group(3)), months.index(long_form.group(2)) + 1,
                                      int(long_form.group(1)))
        if iso is None:
            out.append("CITATION: README.md states no long-form designation date for the entry's date to match")
        elif iso != bib_field(body, "date"):
            out.append("CITATION: the entry is dated %s and README.md designates %s"
                       % (bib_field(body, "date"), iso))
    if bib_field(body, "version") and ("version %s" % bib_field(body, "version")) not in readme:
        out.append("CITATION: README.md states no `version %s`" % bib_field(body, "version"))
    note = bib_field(body, "note") or ""
    if "check" not in note or "selftest" not in note:
        out.append("CITATION: the record's entry note names neither the generator nor its selftest")
    doc_text = "\n".join(read(root, n) for n in DOCS + ["LICENSE"])
    for width in (64, 40):
        for value in sorted(hexes(doc_text, width) - hexes(bib, width)):
            out.append("CITATION: the documents carry the %d-hex value %s and CITATION.bib does not"
                       % (width, value[:16]))
    for value in sorted(hexes(bib, 64)):
        if value[:8] not in doc_text:
            out.append("CITATION: CITATION.bib carries the sha256 %s and no document prints that prefix"
                       % value[:16])
    for pre in sorted(prefixes(doc_text)):
        if not any(h.startswith(pre) for h in hexes(bib, 64)):
            out.append("CITATION: the documents print the digest prefix %s… and CITATION.bib carries no "
                       "sha256 beginning with it" % pre)
    return out


def cell_license(root):
    out = []
    text = read(root, "LICENSE")
    readme = read(root, "README.md")
    for heading in ("1. DOCUMENTS", "2. CHECKER", "3. MECHANISMS"):
        if heading not in text:
            out.append("LICENSE: the licence carries no %s section" % heading)
    m = re.search(r"The prose and tables in (.+?) are licensed", text)
    if not m:
        out.append("LICENSE: no sentence states which files the documents class covers")
    else:
        named = [strip_ticks(x) for x in re.split(r",\s*|\s+and\s+", m.group(1))]
        expected = [n for n in DOCS + OTHER if n not in (CHECKER, "LICENSE")]
        if sorted(named) != sorted(expected):
            out.append("LICENSE: the documents class covers %s and the repository carries %s"
                       % (named, expected))
    if CHECKER not in text:
        out.append("LICENSE: the checker class does not name %s" % CHECKER)
    holder = "Babatope Afolabi · WPWakanda LLC d/b/a Aevov Corporation"
    if holder not in text:
        out.append("LICENSE: the licence does not carry the copyright holder string")
    if holder not in readme:
        out.append("LICENSE: README.md does not carry the copyright holder string")
    if "0009-0002-9146-2587" not in text:
        out.append("LICENSE: the licence carries no ORCID")
    if "Designation 2026-12-14" not in text or "version 1.0" not in text:
        out.append("LICENSE: the licence states no designation date or version")
    if "NOT LICENSED" not in text:
        out.append("LICENSE: the file does not state that the mechanisms carry no licence")
    return out


def cell_boundary(root):
    out = []
    for name in SCANNED:
        text = read(root, name)
        for i, line in enumerate(text.split("\n"), 1):
            for label, pattern in PRIVACY_PATTERNS:
                if pattern.search(line):
                    out.append("BOUNDARY: %s line %d matches the privacy pattern %s" % (name, i, label))
            for label, pattern in OFFERING_PATTERNS:
                if pattern.search(line):
                    out.append("BOUNDARY: %s line %d matches the offering pattern %s" % (name, i, label))
    if not os.path.isfile(os.path.join(root, CHECKER)):
        out.append("BOUNDARY: %s is absent, so the exclusion this cell reports does not hold" % CHECKER)
    return out


def cell_prose(root):
    out = []
    for name in SCANNED:
        for i, line in enumerate(read(root, name).split("\n"), 1):
            if COMMAND_LITERAL in line:
                continue
            for word in BANNED_CASE_SENSITIVE:
                if re.search(r"\b%s\b" % word, line):
                    out.append("PROSE: %s line %d carries the word `%s`" % (name, i, word))
            for phrase in BANNED_PHRASES:
                if phrase in line.lower():
                    out.append("PROSE: %s line %d carries the phrase `%s`" % (name, i, phrase))
    return out


def cell_card(root, ctx):
    if not ctx.get("card"):
        return []
    out = []
    with open(ctx["card"], encoding="utf-8") as fh:
        lines = fh.read().split("\n")
    m = re.search(r"lines (\d+) and (\d+) of the served `README\.md`", read(root, "README.md"))
    if not m:
        return ["CARD: README.md §1 names no line numbers for the two tag slugs"]
    for n, want in ((int(m.group(1)), "- senton"), (int(m.group(2)), "- septon")):
        if n > len(lines):
            out.append("CARD: the card build has %d lines and README.md §1 names line %d" % (len(lines), n))
        elif lines[n - 1] != want:
            out.append("CARD: line %d of the card build is `%s`, not `%s`" % (n, lines[n - 1], want))
    return out


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": "check_sapienta.py"})
    try:
        with urllib.request.urlopen(request, timeout=NET_TIMEOUT) as response:
            return response.getcode(), response.read()
    except urllib.error.HTTPError as exc:
        return exc.code, b""
    except Exception as exc:
        return 0, str(exc).encode("utf-8")


def cell_net(root, ctx):
    out = []
    readme = read(root, "README.md")
    mesh = [i for g in blockquote_items(readme_section(root, "2.")) for i in g if "Senton Haven" in i]
    m = re.search(r"Read at line (\d+) of", readme)
    hub_rows = []
    for header, body in tables(readme_section(root, "10.")):
        if header == cells(SOURCES_HEADER):
            hub_rows = [r for r in body if r[0].startswith("`spaces/") and strip_ticks(r[3]) == "—"]
    if not hub_rows:
        out.append("NET: README.md §10 carries no Hub row, so no route is re-read")
    for row in hub_rows:
        route, path, carries = strip_ticks(row[0]), strip_ticks(row[1]), row[4]
        dm = re.search(r"sha256 `([0-9a-f]{8})…`", carries)
        bm = re.search(r"([\d,]+) B", carries)
        if not dm or not bm:
            out.append("NET: the Hub row for %s states no digest prefix or byte count" % route)
            continue
        want_bytes = int(bm.group(1).replace(",", ""))
        url = "https://huggingface.co/%s/resolve/main/%s" % (route, path)
        code, blob = fetch(url)
        if code != 200:
            out.append("NET: %s answered %s, not 200" % (url, code))
            continue
        got = hashlib.sha256(blob).hexdigest()
        if len(blob) != want_bytes:
            out.append("NET: %s served %d bytes and the record states %d" % (route, len(blob), want_bytes))
        if not got.startswith(dm.group(1)):
            out.append("NET: %s served sha256 %s and the record states %s…" % (route, got[:16], dm.group(1)))
        if path.endswith(".html") and mesh and m:
            want = int(m.group(1))
            served = blob.decode("utf-8", "replace").split("\n")
            if want > len(served):
                out.append("NET: %s has %d lines and README.md §2 names line %d" % (route, len(served), want))
            elif served[want - 1] != "<p>%s</p>" % mesh[0]:
                out.append("NET: the served %s does not carry the quoted sentence at line %d" % (route, want))
    return out


# ---------------------------------------------------------------- the runner

def run(root, ctx):
    findings, skips = [], []
    cells_run = (
        ("FILES", cell_files, root),
        ("ROWS", cell_rows, root),
        ("LABELS", cell_labels, root),
        ("UNEARNED", cell_unearned, root),
        ("EARN", cell_earn, root),
        ("COUNTS", cell_counts, root),
        ("HAVEN", cell_haven, root),
        ("QUOTES", cell_quotes, (root, ctx)),
        ("PINS", cell_pins, (root, ctx)),
        ("DATES", cell_dates, root),
        ("CITATION", cell_citation, root),
        ("LICENSE", cell_license, root),
        ("BOUNDARY", cell_boundary, root),
        ("PROSE", cell_prose, root),
        ("CARD", cell_card, (root, ctx)),
        ("NET", cell_net, (root, ctx)),
    )
    needs = {"PINS": "estate", "CARD": "card", "NET": "net"}
    why = {"PINS": "no --estate checkout", "CARD": "no --card file", "NET": "no --net"}
    for name, fn, arg in cells_run:
        if name in needs and not ctx.get(needs[name]):
            skips.append("%s: skipped, %s" % (name, why[name]))
            continue
        findings.extend(fn(*arg) if isinstance(arg, tuple) else fn(arg))
    return findings, skips


def manifest(root):
    print("manifest of %s" % root)
    print("excluded by name from BOUNDARY and PROSE: %s, which carries the patterns and the banned "
          "words as literals" % CHECKER)
    total, count = 0, 0
    for name in sorted(os.listdir(root)):
        path = os.path.join(root, name)
        if name in DIR_EXCLUDE or not os.path.isfile(path):
            continue
        size = os.path.getsize(path)
        total += size
        count += 1
        print("%-20s %8d B  %s" % (name, size, sha256_file(path)))
    print("%d files, %d bytes" % (count, total))


# ---------------------------------------------------------------- selftest

def sub_once(text, old, new, name):
    if text.count(old) != 1:
        raise SystemExit("selftest: the %s mutation matched %d times, expected 1" % (name, text.count(old)))
    return text.replace(old, new)


def after_line(text, anchor, addition, name):
    lines = text.split("\n")
    hits = [i for i, line in enumerate(lines) if line.startswith(anchor)]
    if len(hits) != 1:
        raise SystemExit("selftest: the %s mutation matched %d lines, expected 1" % (name, len(hits)))
    lines.insert(hits[0] + 1, addition)
    return "\n".join(lines)


def delete_line(text, prefix, name):
    hits = [l for l in text.split("\n") if l.startswith(prefix)]
    if len(hits) != 1:
        raise SystemExit("selftest: the %s mutation matched %d lines, expected 1" % (name, len(hits)))
    return "\n".join(l for l in text.split("\n") if not l.startswith(prefix))


MESH_QUOTE = ("> By coupling base-20 qudit nodes across the global planetary mesh (The Senton Haven) via "
              "Kuramoto phase-locking, the system scales its cognitive resonance friction-free across E8 "
              "(8D), Leech Λ24 (24D), and hyper-dimensional P48 (48D) lattice manifolds.")

MUTANTS = (
    ("FILES", "README.md",
     lambda t: after_line(t, "| `check_sapienta.py` |",
                          "| `NOT-A-FILE.md` | a file that does not exist |", "FILES"),
     "names NOT-A-FILE.md"),
    ("ROWS", "README.md",
     lambda t: delete_line(t, "| SH-3 |", "ROWS"),
     "README.md §3 carries"),
    ("LABELS", "README.md",
     lambda t: sub_once(t, "| SH-1 | A sapient entity's real-world location is revealed publicly, at all "
                           "times | The location is known to an operator and withheld from the world the "
                           "entity acts in | declared |",
                        "| SH-1 | A sapient entity's real-world location is revealed publicly, at all "
                        "times | The location is known to an operator and withheld from the world the "
                        "entity acts in | verified |", "LABELS"),
     "row SH-1 carries the status `verified`"),
    ("UNEARNED", "README.md",
     lambda t: sub_once(t, "| SH-2 | A sapient entity's activity is revealed publicly, at all times | "
                           "The activity is recorded internally and published only on request | declared |",
                        "| SH-2 | A sapient entity's activity is revealed publicly, at all times | "
                        "The activity is recorded internally and published only on request | implemented |",
                        "UNEARNED"),
     "row SH-2 claims `implemented`"),
    ("EARN", "STATUS.md",
     lambda t: sub_once(t, "for the class this record binds | graded | 2026-12-15 | `--estate` re-derives",
                        "for the class this record binds | graded | 2026-12-15 | by hand re-derives", "EARN"),
     "row T-1 is labelled `graded`"),
    ("COUNTS", "STATUS.md",
     lambda t: sub_once(t, "31 rows in 9 tables.", "30 rows in 9 tables.", "COUNTS-status"),
     "STATUS.md states"),
    ("COUNTS", "README.md",
     lambda t: sub_once(t, "0 rows at designation.", "1 rows at designation.", "COUNTS-register"),
     "README.md §7 states"),
    ("HAVEN", "README.md",
     lambda t: sub_once(t, "The estate publishes the name Senton Haven for the planetary mesh.",
                        "The estate publishes the name Senton Haven.", "HAVEN"),
     "uses Senton Haven with no mesh marker"),
    ("QUOTES", "README.md",
     lambda t: sub_once(t, MESH_QUOTE,
                        "> By coupling base-20 qudit nodes across the global planetary mesh (The Senton "
                        "Haven) via Kuramoto phase-locking,\n> the system scales its cognitive resonance "
                        "friction-free across E8 (8D), Leech Λ24 (24D), and hyper-dimensional P48 (48D) "
                        "lattice manifolds.", "QUOTES"),
     "carries a wrapped quotation"),
    ("DATES", "STATUS.md",
     lambda t: sub_once(t, "description is published at line 357 of the base-20 paper HTML | graded | "
                           "2026-12-15 |",
                        "description is published at line 357 of the base-20 paper HTML | graded | "
                        "2027-13-45 |", "DATES"),
     "carries the date 2027-13-45"),
    ("CITATION", "CITATION.bib",
     lambda t: sub_once(t, "orcid         = {0009-0002-9146-2587},",
                        "orcid         = {0000-0001-0000-0000},", "CITATION"),
     "the entry's orcid"),
    ("LICENSE", "LICENSE",
     lambda t: delete_line(t, "3. MECHANISMS", "LICENSE"),
     "carries no 3. MECHANISMS section"),
    ("BOUNDARY", "STATUS.md",
     lambda t: after_line(t, "## S8 The register",
                          "The entity at 40.7128, -74.0060 was read on this date.", "BOUNDARY"),
     "matches the privacy pattern coordinate pair"),
    ("PROSE", "README.md",
     lambda t: sub_once(t, "## 4. What the condition does not require",
                        "## 4. What the condition does not require (wire up)", "PROSE"),
     "carries the phrase `wire up`"),
)

SELFTEST_SKIPS = ("PINS", "CARD", "NET")
SKIP_WHY = {"PINS": "no --estate checkout", "CARD": "no --card file", "NET": "no --net"}


def selftest(root):
    tmp = tempfile.mkdtemp(prefix="sapienta-selftest-")
    failures = 0
    try:
        for name in FILES:
            shutil.copy2(os.path.join(root, name), os.path.join(tmp, name))
        base_findings, base_skips = run(tmp, {})
        print("baseline: %d findings, %d skips" % (len(base_findings), len(base_skips)))
        for f in base_findings:
            print("  BASELINE FINDING %s" % f)
        if base_findings:
            failures += 1
        for cell, filename, transform, expected in MUTANTS:
            work = tempfile.mkdtemp(prefix="mutant-", dir=tmp)
            for name in FILES:
                shutil.copy2(os.path.join(root, name), os.path.join(work, name))
            path = os.path.join(work, filename)
            with open(path, encoding="utf-8") as fh:
                original = fh.read()
            try:
                mutated = transform(original)
            except SystemExit as exc:
                print("MUTANT %-9s %-13s UNBUILDABLE: %s" % (cell, filename, exc))
                failures += 1
                continue
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(mutated)
            findings, _ = run(work, {})
            hit = [f for f in findings if f.startswith(cell + ":") and expected in f]
            print("MUTANT %-9s %-13s %s  findings=%d" % (cell, filename, "FIRED" if hit else "UNFIRED",
                                                         len(findings)))
            if not hit:
                print("  expected a %s finding containing %r" % (cell, expected))
                for f in findings:
                    print("  got %s" % f)
                failures += 1
            same = [f for f in findings if f.startswith(cell + ":")]
            if len(same) > 1:
                print("  NOTE %s produced %d findings in its own cell" % (cell, len(same)))
            leak = [f for f in findings if not f.startswith(cell + ":")]
            if leak:
                print("  LEAK into other cells: %s" % "; ".join(leak))
                failures += 1
            shutil.rmtree(work)
        for cell in SELFTEST_SKIPS:
            print("MUTANT %-9s skipped: %s" % (cell, SKIP_WHY[cell]))
        print("selftest: %d mutants, %d skips named, %d failures"
              % (len(MUTANTS), len(SELFTEST_SKIPS), failures))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return 1 if failures else 0


# ---------------------------------------------------------------- main

def main(argv):
    ctx = {"estate": None, "source": None, "card": None, "net": False, "strict": False}
    root = HERE
    mode = "cells"
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg in ("--estate", "--source", "--card", "--root"):
            i += 1
            if i >= len(argv):
                print("%s takes a value" % arg)
                return 2
            value = argv[i]
            if arg == "--estate":
                ctx["estate"] = value
            elif arg == "--source":
                ctx["source"] = value
            elif arg == "--card":
                ctx["card"] = value
            else:
                root = value
        elif arg == "--net":
            ctx["net"] = True
        elif arg == "--strict":
            ctx["strict"] = True
        elif arg == "--manifest":
            mode = "manifest"
        elif arg == "--selftest":
            mode = "selftest"
        elif arg in ("-h", "--help"):
            print(__doc__)
            return 0
        else:
            print("unknown argument %s" % arg)
            print(__doc__)
            return 2
        i += 1

    if mode == "manifest":
        manifest(root)
        return 0
    if mode == "selftest":
        return selftest(root)

    findings, skips = run(root, ctx)
    for s in skips:
        print("SKIP %s" % s)
    for f in findings:
        print("FINDING %s" % f)
    print("%d cells, %d findings, %d skips, strict=%s"
          % (len(CELLS), len(findings), len(skips), ctx["strict"]))
    if findings:
        print("FAIL")
        return 1
    if skips and ctx["strict"]:
        print("FAIL (strict: %d named skips)" % len(skips))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
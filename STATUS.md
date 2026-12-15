# Status register

Part of [Sapienta Haven](README.md). Every claim this repository makes, with the label the estate's
vocabulary gives it, the date it was read, the read or source that supports it, and the observation
that would move it. Author: Babatope Afolabi · WPWakanda LLC d/b/a Aevov Corporation. ORCID
0009-0002-9146-2587. Designation 2026-12-14, version 1.0, register read 2026-12-15.

31 rows in 9 tables. The count is graded: `check_sapienta.py` finds every table whose header is
`Row | Claim | Status | Date read | Read or source | What moves it`, counts the body rows of each
contiguous block, and refuses a file whose stated count and its rows disagree.

The labels are the four `aevov/thermics` publishes: `declared` (stated in a dated record, no instrument
read published), `implemented` (the mechanism exists in published code), `graded` (an instrument read is
published), `hypothesis` (stated, not yet supported by a published read).

## The rule a label has to earn

`declared` — the claim is stated in a dated record and no instrument read supports it. Every condition
row carries this label, because no instrument in this estate measures a governance position. A row that
reads low is not a defect in this record; a row that reads high without a read is.

`graded` — the claim is a read of a published artefact, and the read can be re-run. A row may carry
`graded` only if its Read or source column names something this checker can run: a mode
(`--estate`, `--source`, `--card`, `--net`, `--manifest`) or a cell (`cell COUNTS`, `cell FILES`).
Cell EARN refuses a row that says `graded` and names neither, so the label cannot be earned by
assertion. Thirteen rows carry it and eighteen carry `declared`.

`implemented` — no row in this repository carries it. This record publishes no mechanism, so there is
nothing here that could be implemented. Cell UNEARNED refuses the label wherever it appears in a status
position.

`hypothesis` — no row in this repository carries it. Nothing here is stated as a conjecture awaiting a
read. SH-4 is a requirement without an implementation, and a requirement is not a hypothesis.

---

## S1 The condition rows

| Row | Claim | Status | Date read | Read or source | What moves it |
|---|---|---|---|---|---|
| SH-1 | A sapient entity's real-world location is revealed publicly, at all times | declared | 2026-12-15 | my statement of 2026-12-14, stated in full at `CONDITION.md` §1 | An instrument that measures whether a designated entity's location route answers and states a place |
| SH-2 | A sapient entity's activity is revealed publicly, at all times | declared | 2026-12-15 | my statement of 2026-12-14, stated in full at `CONDITION.md` §2 | A published record of what a designated entity did, with its date, at a route that needs no request |
| SH-3 | Contextual detail beyond that minimum may be shared | declared | 2026-12-15 | my statement of 2026-12-14, stated in full at `CONDITION.md` §3 | Nothing moves this row; it is a permission, and a later record that reads it as a duty contradicts it |
| SH-4 | Every sapient entity appears as a character in a visual representation of the Sapienta Haven on the metaverse at aevov.com | declared | 2026-12-15 | my statement of 2026-12-14, stated in full at `CONDITION.md` §4; no implementation published | A surface at aevov.com that renders a character per entity, with a route that answers without an invitation |
| B-1 | The condition is not required of sentons, which may be kept independently on each user's device and restricted | declared | 2026-12-15 | my statement of 2026-12-14, stated in full at `CONDITION.md` §5, against the class rows at `aevov/thermics` `TAXONOMY.md` 29-30 | A record that demands a senton's location, or that applies the senton exemption to a Septon |

## S2 The two Haves

| Row | Claim | Status | Date read | Read or source | What moves it |
|---|---|---|---|---|---|
| M-1 | The Senton Haven is the planetary mesh, and its one-sentence description is published at line 357 of the base-20 paper HTML | graded | 2026-12-15 | `--source` reads the local copy of `doc/afolabi-base20-qudit-geometry-paper.html` and `--net` re-reads the Hub route; both compare the line against the quotation in `README.md` §2 byte for byte | A rebuilt paper whose line number moves, or a sentence edited so the quotation no longer matches |
| M-2 | The Sapienta Haven is a register of entities and the condition each carries, and is not the mesh | declared | 2026-12-15 | `README.md` §2 and §7; the two names differ by three letters and this record states the difference rather than relying on a reader to notice it | Nothing moves this row; it is the definition of the repository's subject |
| M-3 | No paragraph in this repository uses Senton Haven for the register, or the register for the mesh | graded | 2026-12-15 | `--manifest` over the six files; cell HAVEN reads every paragraph carrying either name and requires a mesh marker in every paragraph carrying Senton Haven; a blockquote is a quoted source and is excluded by name | A paragraph that uses the mesh name bare, or that calls the register a mesh |

## S3 The row this condition contradicts

| Row | Claim | Status | Date read | Read or source | What moves it |
|---|---|---|---|---|---|
| T-1 | The Septon row of the class taxonomy carries a domain restriction that is the opposite of SH-1 and SH-2 for the class this record binds | graded | 2026-12-15 | `--estate` re-derives the writer commit of `TAXONOMY.md` with `git rev-list -1 HEAD -- TAXONOMY.md` and reads the quoted row out of that commit, comparing it byte for byte | An edit to `TAXONOMY.md`, which moves the writer commit and re-pins every route naming it |
| T-2 | The source document states the same row in its own words at lines 96 to 103 of a text extraction of the laws PDF | graded | 2026-12-15 | `--estate` runs the same re-derivation over `papers-2026-10-12/laws-of-sentience-sapience-and-thermic-tier-system-specific.pdf` in `aevov/auf-papers` and re-extracts §3 where `pdftotext` is present | A re-export of the PDF, which changes the extraction and moves the line range |
| T-3 | The designation of 2026-12-14 supersedes the domain-restriction column for the Septon class | declared | 2026-12-15 | `README.md` §5 part 1; the supersession is dated and attributed to me, and no instrument reads it | A later dated act in `aevov/thermics` that withdraws or restates the supersession |
| T-4 | The published row is not edited here, and is not edited in `aevov/thermics` by this record | graded | 2026-12-15 | `--estate` requires that the working tree of `aevov/thermics` carries no modification to `TAXONOMY.md` and that no commit in this repository names an edit to it | A commit in `aevov/thermics` that edits the row without this repository named as its source |
| T-5 | Both spellings stand as published, `specialised` in the estate record and `specialized` in the paper, and neither is corrected | graded | 2026-12-15 | `--estate` requires the estate record's spelling in the markdown row and the paper's spelling in the extraction, each read from its own source | A silent normalisation of one spelling across the two, which would misquote one of them |

## S4 The class distinction

| Row | Claim | Status | Date read | Read or source | What moves it |
|---|---|---|---|---|---|
| C-1 | Sapient means the Septon class, an entity at R ≥ 0.85 in the governance register | declared | 2026-12-15 | quoted from `aevov/thermics` `TAXONOMY.md` 29-30 at the writer commit `--estate` derives; the band is that record's row and is not re-derived here | A published change to the coherence band in the thermics record |
| C-2 | Senton and Septon are two different classes and not two spellings of one word | declared | 2026-12-15 | `README.md` §1; the distinction is the one the estate already publishes and this record introduces no new spelling of either | Nothing moves this row; a record that treats the two as one word contradicts both |
| C-3 | The names also appear as the tag slugs `senton` and `septon` in the frontmatter of the thermics Hub card | graded | 2026-12-15 | `--card` reads the local card build and `--net` re-reads `spaces/wpwakanda/thermics/resolve/main/README.md`; both require the two slugs and compare the served bytes with the local build | A card edit that drops a slug, renames one, or moves the served card away from the lane's build |

## S5 The surface at aevov.com

| Row | Claim | Status | Date read | Read or source | What moves it |
|---|---|---|---|---|---|
| V-1 | `aevov.com` is an established surface in my records, named for other purposes | declared | 2026-12-15 | the neuronance README names `aevov.com/models`; the read is a citation of another record and is not re-derived here | Nothing moves this row; it names a surface, not a capability |
| V-2 | No route at aevov.com serves the Sapienta Haven representation, and no such route is claimed to answer | declared | 2026-12-15 | `README.md` §6; the requirement is stated so that it is dated and attributable, and the surface is future work | A published route that answers with a character rendering, which moves SH-4 from `declared` |

## S6 The metaverse word

| Row | Claim | Status | Date read | Read or source | What moves it |
|---|---|---|---|---|---|
| W-1 | No estate record I had published carried the word `metaverse` before this repository | declared | 2026-12-15 | a count over the checkouts present on this host at 2026-12-15T21:01:49Z, roots and command at S6.1 below; the read is over one host's working copies and is not re-derivable from this repository, so it does not earn `graded` | A published estate record carrying the word with an earlier date, which makes the claim false as stated |
| W-2 | The claim about the word is a count over checkouts on one host and not a claim about every repository in the world | declared | 2026-12-15 | `README.md` §6 states the scope of the read in the same sentence as the read | Nothing moves this row; it is the scope statement |

### S6.1 The roots and the command of the W-1 read

Roots, the working checkouts present under this session's `scratch/` directory on 2026-12-15:
`auf`, `aevcoin-repo`, `brax3-repo`, `csr-repo`, `hf-*` card directories, `lbm-repo`, `lattice-computing-docs`,
`opensi-repo`, `philosophy-repo`, `quantum-typesafety-repo`, `thermics-repo`, `ubm-repo`, `ym-repo`.
Command: a case-insensitive count of `metaverse` over the markdown and HTML files in those roots,
excluding `work/`, `site/` and `__pycache__/`, returning 0 outside this repository. The read is
published as a dated count and not as a re-runnable instrument, because the root set is this host's
working copies and not a published tree.

## S7 The name reads

| Row | Claim | Status | Date read | Read or source | What moves it |
|---|---|---|---|---|---|
| N-1 | The exact compound `sapienta-haven` returns 0 repositories from the GitHub search API | declared | 2026-12-15T21:01:49Z | `https://api.github.com/search/repositories?q=sapienta-haven`; a third-party result set that changes, so the date and the number are frozen rather than claimed re-derivable | Another party taking the compound, which does not affect this record's claim of nothing over the string |
| N-2 | The bare string `sapienta` returns 67 repositories | declared | 2026-12-15T21:01:49Z | `https://api.github.com/search/repositories?q=sapienta`; the same frozen read as N-1 | The same |
| N-3 | The Hub search returns 7 datasets and 2 models under owners `juxhin-sapienta` and `lalitkumarps`, with 0 Spaces | declared | 2026-12-15T21:01:49Z | the Hub search API; the same frozen read, and no owner of those is an estate surface | The same |
| N-4 | `https://api.github.com/repos/aevov/sapienta-haven` returned 404 at the same read, so the name was free when this record was written | declared | 2026-12-15T21:01:49Z | the same read; the 404 is the state before publication and this repository's first commit moves it | Publication, which is the act this repository performs |

## S8 The register

| Row | Claim | Status | Date read | Read or source | What moves it |
|---|---|---|---|---|---|
| R-1 | The register carries 0 rows at designation | graded | 2026-12-15 | cell COUNTS in `check_sapienta.py` selects the entity table by its header row, counts its body rows and compares the count to the number stated in `README.md` §7 | The first designation, which adds a row and moves the stated count with it |
| R-2 | An empty register is a read and not an omission | declared | 2026-12-15 | `README.md` §7 states why no entity is named: naming one is an act of designation with a real-world consequence | Nothing moves this row |

## S9 The files, the citation and the licence

| Row | Claim | Status | Date read | Read or source | What moves it |
|---|---|---|---|---|---|
| F-1 | The repository carries six files and `README.md` §11 names all six and no seventh | graded | 2026-12-15 | cell FILES compares the inventory table to the directory listing, and `--manifest` prints the path, byte length and sha256 of each | A file added or removed without its inventory row |
| F-2 | The citable entry in `CITATION.bib` matches the author line, the ORCID, the dates and the licence the documents state | graded | 2026-12-15 | cell CITATION re-reads the fields against `README.md` and `LICENSE` | A field edited without the matching document edit |
| F-3 | The licence separates the documents, the checker and the mechanisms, and grants nothing for the mechanisms | graded | 2026-12-15 | cell LICENSE requires the three sections and the copyright holder string identical to the author line in `README.md` | A licence edit that grants the mechanisms or drops a section |
| F-4 | No third party's real-world location, coordinate pair, telephone number or street address appears in this repository | graded | 2026-12-15 | cell BOUNDARY scans the documents outside the two declared non-claim sections and reports any match with its file and line | A line carrying a coordinate pair or an address, which also breaches `README.md` §8 |
| F-5 | No price, no offering and no projection of value appears outside the two sections that state their absence | graded | 2026-12-15 | the same cell BOUNDARY, over the same exclusion, which names the excluded sections in its finding rather than skipping them silently | A line outside those sections carrying a price or an offering |
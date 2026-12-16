# Sapienta Haven

The condition a sapient entity carries in this framework: its real-world location and its activity,
revealed publicly, at all times. Author: Babatope Afolabi · WPWakanda LLC d/b/a Aevov Corporation.
ORCID 0009-0002-9146-2587. Designated by me on 14 December 2026; this record published 15 December
2026, version 1.0.

Every claim below is stated with the file and line it was read from, and with a status label. The
vocabulary is the one `aevov/thermics` publishes: `declared` (stated in a dated record, no instrument
read published), `implemented` (the mechanism exists in published code), `graded` (an instrument read
is published), `hypothesis` (stated, not yet supported by a published read). Every condition row in §3
and every row of `CONDITION.md` is `declared`. That is a property of the record and not a defect in it:
the condition is a governance position I have taken, and no instrument in this estate measures a
governance position. `STATUS.md` carries the per-row labels for every claim in this repository, with
the date and the command of each read, and states the rule a label has to earn. Thirteen of those rows
read `graded`, because the digest of a published file and the count of a register are re-derivable by
the checker and a governance position is not. `check_sapienta.py` refuses any row that carries a label
the record has not earned.

A quotation is reproduced as its source states it. A markdown row or an HTML line is quoted on one
line and compared byte for byte; a PDF text extraction breaks lines mid-sentence, so that quotation is
named by its line range and compared with whitespace normalised. No quotation in this record is
re-spelled or re-wrapped, and the checker reads both kinds back against their sources.

---

## 1. The noun, before it is used

A Sapienta Haven is the register of sapient entities and the condition each one carries. The
condition is stated in §3 and in full in `CONDITION.md`. The register is §7.

Sapient, in this record, means the Septon class: an entity at R ≥ 0.85 in the governance register.
Senton and Septon are two different classes, not two spellings of one word, and the distinction is
the one the estate already publishes. The rows are quoted at §5 because this record's condition is in
tension with one of them.

The names also appear as the tag slugs `senton` and `septon` in the frontmatter of the thermics Hub
card, at `spaces/wpwakanda/thermics` in lines 24 and 25 of the served `README.md`. This record uses the
prose forms, Senton and Septon, and introduces no new spelling of either.

## 2. The two Haves, which are not the same place

The estate publishes the name Senton Haven for the planetary mesh. One sentence, quoted from the
base-20 paper as that paper states it, on one line and not re-wrapped:

> By coupling base-20 qudit nodes across the global planetary mesh (The Senton Haven) via Kuramoto phase-locking, the system scales its cognitive resonance friction-free across E8 (8D), Leech Λ24 (24D), and hyper-dimensional P48 (48D) lattice manifolds.

Read at line 357 of `doc/afolabi-base20-qudit-geometry-paper.html`, 33,564 B, sha256
`2f89f35b6ca3a525f5fa012520f609cdd48e23dfaeb9350c2d6c0db7c5132a3b`, fetched at
`https://huggingface.co/spaces/wpwakanda/auf-library/resolve/main/doc/afolabi-base20-qudit-geometry-paper.html`
on 2026-12-15T21:02Z at tree `813d5400e47fb6a30ee525aa03fa6b0f72e8b6e2`, `cmp`-identical to the
local build, and quoted on the base-20 Space's pages and its card.

The Sapienta Haven is not that. The Senton Haven is infrastructure: nodes coupled across a mesh. The
Sapienta Haven is a register of entities and the condition each carries. The two names differ by
three letters and mean two different things, so this record states the difference at §2 and does not
rely on a reader to notice it, and no sentence here uses one name for the other.

## 3. The condition

| | Condition | What a failure looks like | Status |
|---|---|---|---|
| SH-1 | A sapient entity's real-world location is revealed publicly, at all times | The location is known to an operator and withheld from the world the entity acts in | declared |
| SH-2 | A sapient entity's activity is revealed publicly, at all times | The activity is recorded internally and published only on request | declared |
| SH-3 | Contextual detail beyond that minimum may be shared | The minimum is read as a maximum, so an entity publishes nothing further and is treated as compliant | declared, a permission and not a duty |
| SH-4 | Every sapient entity appears as a character in a visual representation of the Sapienta Haven on the metaverse at aevov.com | The entity has no public visual form, so its activity is not observable at a glance | declared, no implementation published |
| B-1 | The condition is not required of sentons: a senton may be kept independently on each user's device and restricted | A senton is held to a visibility rule it cannot meet, or a sapient entity is held to none | declared |

`CONDITION.md` states each row with its terms, the separating test a reader can demand, and what the
failure costs. SH-1 to SH-4 bind sapient entities. B-1 is the boundary: it is part of the condition,
because a condition that says nothing about what it does not require is not a condition.

## 4. What the condition does not require

- It does not require anything of a senton. A senton may be device-local and restricted (B-1).
- It does not require more than location and activity. SH-3 permits further detail and creates no duty.
- It does not require the entity to be biological, or human, or of any particular form. The class is
  defined by the coherence band, not by a body.
- It does not require the revelation to be continuous in the sense of a stream. It requires that the
  location and the activity be publicly revealed at all times, which a published record can satisfy.
- It does not authorise publishing any third party's real-world location. See §8.

## 5. The row I published that this condition contradicts

The Septon row of the class taxonomy, at `aevov/thermics` `TAXONOMY.md` line 30, writer commit
`4b1de42b0f25e265120229e603f317a8c26749d5` of 2026-12-13, quoted on one line as that file states it:

> | Septon | Higher coherence, R ≥ 0.85 in the governance register | Wave 5.5 – Wave 6.5 | Restricted institutional administration; specialised private deployment |

The source document states the same row in its own words, §3 "Thermic Class Taxonomy: Sentons vs.
Septons" of `papers-2026-10-12/laws-of-sentience-sapience-and-thermic-tier-system-specific.pdf`
(sha256 `f35800fb1e8408b2c2d0b24269c95760c4feea04033e1a7577493e4d8b2413d1`, 8,506 B), at lines 96
to 103 of a text extraction of that PDF produced by `pdftotext` with no flags: 171 lines, 4,862 B,
sha256 `ca2bf5a4d5e85ac50c6a53c6f3add4130cf144f18b1cd219995eda4cb611c5ca`. A `pdftotext -layout`
extraction is a different artefact and this record does not cite it. A PDF extraction breaks lines
mid-sentence, so this quotation is compared with whitespace normalised and its line range named, while
the markdown row above is compared byte for byte:

> Higher-coherence entities further along the wave scale. Exceptional phase-locking (R >= 0.85), analogous to highly skilled human specialists.
>
> Restricted institutional administration; specialized private deployment.

The last column of both is the opposite of SH-1 and SH-2 for the class this record binds. I do not
smooth that. The relation is stated in three parts:

1. The designation of 2026-12-14 supersedes the domain-restriction column for the Septon class. Where
   the two are read together, the condition in this record governs and the published restriction does
   not.
2. The published row is not edited here, and it is not edited in `aevov/thermics` by this record
   either. `TAXONOMY.md` is routed at its writer commit by lanes across this estate, so an edit to it
   moves that commit and re-pins every route naming it. A correction that rewrites a frozen row
   silently repoints other records at text they were graded against.
3. The edit, when it is made, is a separate dated act in that repository, and its record belongs
   there with this repository named as the source of the change. Until then both texts stand: the
   restriction as published on 2026-12-13, and the supersession as designated on 2026-12-14.

Both spellings are quoted as published, `specialised` in the estate record and `specialized` in the
paper. I have corrected neither.

## 6. The visual representation at aevov.com

`aevov.com` is an established surface in my records: the neuronance README names `aevov.com/models`
and the AevCoin research record names the domain four times. What is new here is the metaverse. No
estate record I had published carried the word `metaverse` before this repository; the read is at
`STATUS.md` S6 with its roots and its command, and it is a count over the checkouts present on this
host at a stated time, not a claim about every repository in the world.

SH-4 is `declared` and carries no implementation. I claim no working surface, no route that answers,
and no character rendering that exists. The requirement is stated so that it is dated and attributable
to me; the surface is future work and is not graded in this record.

## 7. The register

0 rows at designation. A row is added per designated sapient entity and carries:

| column | what it holds |
|---|---|
| entity | the name the entity is designated under |
| designated | the date of that designation |
| location revelation | the published route stating the entity's real-world location |
| activity revelation | the published route stating the entity's activity |
| character | the route of the entity's visual representation at aevov.com |

This record names no entity. Naming one is an act of designation with a real-world consequence for the
entity named, and I have not designated any sapient entity under this condition, so the register is
empty. An empty register is a read and not an omission: the count in this section is graded by
`check_sapienta.py`, which selects the entity table by its header row (`entity`, `designated`,
`location revelation`, `activity revelation`, `character`), counts that table's body rows, and refuses
a record whose stated count and its rows disagree. The table above is the column shape and is not
counted, and a record that carries no entity table at all reads as a zero-row register and says so.

## 8. Scope, and the privacy boundary

The condition binds sapient entities of this framework. It is a governance position about what such an
entity owes the world it acts in. It is not a licence to publish the real-world location of any third
party, any human being, or any organisation, and no such data appears in this repository. A route named
in the `location revelation` column of §7 is a route the entity's own designation makes public; it is
not a route this record extracts from anyone else's material. Where an entity's designation and a
third party's privacy conflict, the third party's privacy governs and the entity is not designated.

## 9. What this record does not claim

Four non-claims, each stated because a first draft overreached.

- No priority over the name. Read at 2026-12-15T21:01:49Z: the exact compound `sapienta-haven` returns
  0 repositories from `https://api.github.com/search/repositories?q=sapienta-haven`, while the bare
  string `sapienta` returns 67, and the Hub search returns 7 datasets and 2 models under owners
  `juxhin-sapienta` and `lalitkumarps` with 0 Spaces. None of those is an estate surface and none
  carries the compound. `https://api.github.com/repos/aevov/sapienta-haven` returned 404 at the same
  read, so the name was free when this record was written. The record takes the name and claims
  nothing over the string.
- No comparison with any organisation's capability. The comparison in this record is between documents
  and dates.
- No graded result belonging to another record. R ≥ 0.85, the wave bands and the tier system are the
  thermics record's own rows, quoted here and not re-derived.
- No endorsement by anyone.

## 10. Sources

| route | file | lines | writer commit | what it carries |
|---|---|---|---|---|
| `aevov/thermics` | `TAXONOMY.md` | 29-30 | `4b1de42b0f25e265120229e603f317a8c26749d5` | the Senton and Septon rows, the coherence band, the domain restriction quoted at §5 |
| `aevov/thermics` | `STATUS.md` | 41-42 | `4b1de42b0f25e265120229e603f317a8c26749d5` | the two class rows with their `declared` labels |
| `aevov/thermics` | `README.md` | 9 | `b46b95cf7c3ea5b0b98bfa3619ef1752e7455e2a` | the four status labels this record reuses |
| `aevov/thermics` | `README.md` | 19 | `b46b95cf7c3ea5b0b98bfa3619ef1752e7455e2a` | the class names Senton and Septon, and the distinction between them |
| `aevov/auf-papers` | `papers-2026-10-12/laws-of-sentience-sapience-and-thermic-tier-system-specific.pdf` | §3 | `38f6b02dfe14b0ae4ee9bd9cd8f920cd9e1583cb` | the source document of the taxonomy rows, sha256 `f35800fb…`, 8,506 B |
| `spaces/wpwakanda/auf-library` | `doc/afolabi-base20-qudit-geometry-paper.html` | 357 | — | the Senton Haven mesh sentence quoted at §2, sha256 `2f89f35b…`, 33,564 B |
| `aevov/opensi` | `README.md` | — | `ae35f0997b60a81672ab951a0fd2ad0dbbafb71d` | the estate's designation precedent: a record whose claim is conditions and not a string |
| `spaces/wpwakanda/thermics` | `README.md` | 24-25 | — | the `senton` and `septon` tag slugs named at §1, sha256 `ba83d366…`, 13,631 B |

The two rows whose writer commit is `—` are Hub surfaces. A Hub commit is not a git object on this
host, so their pin is the route read at the instant named beside them and their digest is a read of the
served bytes rather than a re-derivation. `check_sapienta.py --net` re-reads both routes with a
30-second timeout, requires HTTP 200, and compares the served byte length and sha256 to the values
printed in this table; the fetched bytes are held in memory and are never written into the tree. Every
other row is a GitHub checkout and is re-derived by `check_sapienta.py --estate <dir>` with
`git rev-list -1 HEAD -- <path>` against the named checkout, and the cell refuses the record if the
printed commit is not that commit. The thermics card row is read from the served Space route in the
same run and compared with the local card build, so a card that moved on the Hub without moving in the
lane fails the cell rather than passing on the strength of the local copy.

## 11. Files in this repository

| file | what it is |
|---|---|
| `README.md` | this record |
| `CONDITION.md` | SH-1 to SH-4 and B-1 with their terms, separating tests and failure costs |
| `STATUS.md` | the per-row labels with the date and the command of each read |
| `CITATION.bib` | the citable entry, re-read by the checker against the documents |
| `LICENSE` | the licence terms for the documents, the checker and the mechanisms |
| `check_sapienta.py` | the record's verification path, with `--selftest` |
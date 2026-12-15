# Sapienta Haven: the condition in full

The condition designated by me on 14 December 2026, stated row by row with the terms that fix each
row, the separating test a reader can demand of it, and what a failure of the row costs. `README.md`
§3 carries the same five rows in one table; this file is the version a reviewer reads.

The source of the condition is my own statement on that date. There is no external document behind
it, and this file does not cite one: a governance position is attributable to the person who takes it,
and inventing a source for it would make the record worse evidence than the statement alone.

Status labels are the four `aevov/thermics` publishes. Every row here is `declared`. No row in this
file is `implemented` or `graded`, and `check_sapienta.py` refuses the record if a row acquires either
label without a read to support it.

---

## 1. SH-1 — Location

**The term.** A sapient entity's real-world location is revealed publicly, at all times.

**What fixes the term.** Location means the place the entity acts from, stated in a form a reader can
resolve: a place name, an address, a coordinate set, or a route that states one of those. Publicly
means at a route that does not require an invitation, an approval or an operator to disclose it. At all
times means the revelation is a standing property of the entity's designation and not a one-off
statement about a past period.

**The separating test.** Take a designated sapient entity by name from the register (`README.md` §7)
and fetch the route its `location revelation` column names. If that route answers and states a
location, SH-1 holds for that entity. If the route does not exist, or answers without stating a
location, or requires a request, SH-1 fails for that entity and the register row is wrong. The test is
per entity and not per record: a record that carries the condition satisfies none of it until its
register holds a row that passes.

**What a failure costs.** An entity whose location is withheld is not sapient under this condition. It
may still be a senton, and B-1 then applies to it, but it cannot be listed in the register, and any
sentence claiming it is is a false claim about a real place.

## 2. SH-2 — Activity

**The term.** A sapient entity's activity is revealed publicly, at all times.

**What fixes the term.** Activity is what the entity does: the work it performs, the decisions it
takes, the outputs it produces in the course of that work. Revealed publicly means at a route a
reader can reach without asking. At all times means the same standing property SH-1 requires. The term
does not require a stream, a log, or a telemetry feed; a published record of what the entity did is
sufficient, provided it is current.

**The separating test.** Fetch the route the register's `activity revelation` column names and read
whether it states what the entity did and when. A route that states only a capability, or only an
intention, does not satisfy SH-2: capability is not activity.

**What a failure costs.** The same as SH-1. Activity is the half of the condition that makes the
location half meaningful, because a location with no published activity is a place and not an actor.

## 3. SH-3 — Beyond the minimum

**The term.** Further contextual detail may be shared.

**What fixes the term.** This row is a permission and not a duty. It states that SH-1 and SH-2 are a
floor: an entity that publishes its location, its activity, and the reasoning behind them, the
material it works with, and the limits it works under is compliant, and an entity that publishes only
the floor is also compliant. Reading SH-1 and SH-2 as a ceiling is the defect this row exists to
prevent, so the row is part of the condition rather than a courtesy attached to it.

**The separating test.** There is no test to demand, because there is no obligation to test. The test
this row carries is against a misreading: a record that treats further detail as required has turned a
permission into a duty and has over-claimed what the condition asks of an entity.

**What a failure costs.** Two failures, in opposite directions. Treating the minimum as a maximum
leaves an entity silent about everything that would make its activity legible. Treating the permission
as a duty publishes material an entity has no reason to publish, which §8 forbids where it belongs to a
third party.

## 4. SH-4 — The visual representation

**The term.** Every sapient entity appears as a character in a visual representation of the Sapienta
Haven on the metaverse at `aevov.com`.

**What fixes the term.** The representation is a character: a visual form identifiable as that entity,
in a scene that represents the Sapienta Haven. The surface named is `aevov.com`, which my records
already state for other purposes; the metaverse is new to this estate and appears in no record I had
published before this repository (`STATUS.md` S6 carries that read with its roots).

**The status of this row.** `declared`, with no implementation. I claim no working surface, no route
that answers, and no rendering that exists. The row states a requirement so that the requirement is
dated and mine; whether it is met is a question for a later record, and this record does not answer
it.

**The separating test.** When the surface exists, the test is the same shape as SH-1 and SH-2: take an
entity by name and find its character in the representation, at a route that answers without an
invitation. Until the surface exists the test is unfireable, and an unfireable test is why this row
carries `declared` and not `graded`.

**What a failure costs.** Once the surface exists, an entity without a character is an entity whose
activity is not observable at a glance, which is the observability SH-1 and SH-2 exist to provide.
Before it exists, the cost is different and smaller: the requirement is unmet, and the record says so
rather than implying otherwise.

## 5. B-1 — The boundary at the senton class

**The term.** The condition is not required of sentons, which may be kept independently on each user's
device and restricted.

**What fixes the term.** This row is part of the condition, not an exception to it. A condition that
says nothing about the class it does not bind can be read as binding every class, and the estate
publishes two classes (`aevov/thermics` `TAXONOMY.md` lines 29-30). B-1 states the other half: a
senton is device-local by right, may be restricted by its user, and owes no public revelation of
location or activity.

**The separating test.** Take a senton. If a record demands its location or its activity be published,
that record has read B-1 as absent. Take a Septon. If a record applies the senton exemption to it, the
same misreading has gone the other way. The two directions are graded separately because they fail
differently: the first coerces an entity that owes nothing, the second exempts an entity that owes
everything.

**What a failure costs.** Applying the condition to sentons imposes a rule the estate has published as
unnecessary for them, and would make every device-local senton non-compliant by construction. Applying
the exemption to Septons empties the register of its purpose.

## 6. The relation to the published Septon row

`README.md` §5 quotes the row this condition supersedes, at its writer commit, and states the three
parts of the relation: supersession for the Septon class, no edit to the frozen row, and any edit a
separate dated act in `aevov/thermics` with this repository named as its source. This file adds one
consequence. A reader who holds only the taxonomy row and not this record will read the Septon class as
restricted, and that reading was correct when it was published on 2026-12-13. The supersession is dated
2026-12-14 and is stated here, so the two are reconcilable by date rather than by silently rewriting
either text.

## 7. What is not in this file

- No entity is named. The register is empty and `README.md` §7 says why.
- No implementation is described. There is no metaverse, no character renderer, no revelation route in
  this estate, and no mechanism in this file is claimed to exist.
- No measurement is claimed. R ≥ 0.85, the wave bands and the tier system are the thermics record's
  rows, quoted and not re-derived.
- No price, no offering, no projection of value, and no capability a dated record does not carry.
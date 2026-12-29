# Character Explorer: tips and details

Starting it: see the [README](../README.md).

## Signature spells (spontaneous casters)

Fantasy Grounds has **no marker for signature spells**. If you use the
[Heightened Cast extension](https://github.com/mbastian71/fg-pf2e-player-extensions), tick your
signature spells there: this tool reads the ticks, and you need nothing else from this section.

Without it, the tool infers them from how you list your spells.

**Do this** (the standard FG workaround): keep a **heightened copy of each signature
spell at every castable rank**. For example, a signature *Fireball* known at rank 3
gets listed once at rank 3, 4, 5, 6, 7 … up to your top slot. You may optionally
prefix each copy with a marker like `(S)` — `(S) Fireball` — but the marker is
purely cosmetic; detection is marker-agnostic.

The explorer recognises that contiguous run of copies, **collapses it into a single
row with a rank-range badge** (e.g. `Fireball  [ranks 3–7]`), and the **Data Health**
check warns you if a rank is missing or if two different signatures collide at the
same rank.

A rank in the name is fine: `Heal Rank 5` or `Heal Grad 5` counts as *Heal*. A number in the tag says
at which rank you took the signature: `Heal Rank 5 (S2)`.

**Avoid these**, they can't be recognised:

- **Copies with gaps between the ranks**, unless they carry a tag such as `(S2)`.
- **A lone placeholder entry** named e.g. `Signature Spells`. It's just a note — the
  tool has nothing to group.

In short: **one copy per rank, contiguous ranks, identical spell name** → the nicest
overview.

## Naming tags (optional)

The **Data Health** check counts spells known per rank — a spontaneous repertoire
should be the same width at every rank. Rows that *aren't* spells known throw that
count off, so mark them with a tag of **1–3 capital letters**, at the very start or
the very end of the name:

- **Granted / bonus spells** that don't count against your repertoire —
  `(B) Haste`, `Divine Lance (MA)`.
- **Cast from another list using these slots** — `(HC) Heal`.
- Tags starting with **S** are signature markers and still count as a spell known —
  `(S) Fireball`, `Ferrous Form (S8)`.
- A **leading `*`** marks the rank a signature spell was *taken* at — the row that
  spends the repertoire slot: `*(S) Blazing Bolt` at rank 5, with `(S)` copies at
  the other ranks. Worth adding, since a signature can be heightened *below* that
  rank and the lowest copy is otherwise only a guess. Tags stack:
  `*(S) (B) Force Barrage`. Copies are optional — keep them only at the ranks you
  want listed. Once a list uses stars, a signature without one is reported, since
  there's no longer a safe guess for where it was taken.

The capital letters and the position matter: they're what keeps a parenthetical
that's part of the spell's own name — `Ignition (Amp)`, `Dragon Form (Red)` — from
being mistaken for a tag.

None of this is required; untagged rows are simply counted, and a rank may then be
reported as having one too many. Slot placeholders (a row with neither traits nor
traditions, e.g. `(1st) Halcyon Speaker`) and spells that aren't on your
repertoire's tradition are recognised without a tag — the latter is flagged so you
can decide.

**Sorcerers: keep a legend in your Notes.** Only Sorcerers need this — signature
and bloodline tags are theirs. Put a short block in the character's Notes in
Fantasy Grounds so your GM and group can read the sheet the way you do:

```
<codes>
"^*(S)" Signature Spell taken on this level
"^(S)" Signature Spell
"^(B)" Bloodline Spell
"^ ";Wiz Spellbook from Sorcerer list
</codes>
```

The explorer doesn't read the block — it follows these conventions on its own — so
it's for people, not the tool. The last line is the one marker not listed above: a
**leading space** on a spellbook spell you also know as a Sorcerer, which the
Spells tab shows as a **↔ Sorcerer** badge.

## Popups for spells on items (optional)

Fantasy Grounds only exports rules text for spells in a character's own spell lists, so
most spells on a staff or wand have no popup and link to Archives of Nethys instead. If
you have Fantasy Grounds and its PF2 modules on the same machine, run:

```
python3 tools/build_spell_library.py
```

This writes `exports/spell_library.json`, which the explorer loads by itself when served
over http. If you open the page as a `file://`, pick the file along with your character.
The file is git-ignored because it copies your module content, so please don't publish it.

## What Data Health checks

- **Wrong: fix these.** AC, saves, attacks, HP, skills and proficiency that don't add up; the same
  bonus typed in *and* given by an effect (Fantasy Grounds adds both); more prepared spells than
  slots; spells below their own rank; focus points or spell DCs that don't fit; more than 10
  invested items or two in one place; effects that do nothing.
- **Please check.** Bonuses nothing explains, worn items whose bonus is missing, Bulk, signature
  spells, spells known per rank, legendary skills, entries listed twice, old damage types.
- **Known mistakes in the Fantasy Grounds modules.** 35 spells, items and feats whose dice,
  duration or effect are wrong in the official modules. The
  [Character Fixes extension](https://github.com/mbastian71/fg-pf2e-character-fixes) corrects
  them with `/fix`. The list comes from the characters of one group, so it isn't complete.
- **Hints**, folded away: nothing to fix, but good to know.

These checks need no rules data, so they can't judge feats, prerequisites or choices per level. With the rules data, those are compared too. To judge a
whole build, let an AI assistant audit the export with [pf2e-mcp](https://github.com/mbastian71/pf2e-mcp).

## Changing automation

A guided builder writes Fantasy Grounds effect and automation strings: skill, save, AC, initiative, attack, damage, spell DC, resistance, speed, senses and HP.
Edit an item's automation, then download the modified `.xml` and import it into Fantasy Grounds. Don't add automation for a bonus you already typed in: it
would count twice.

## Tests

`python3 tests/run.py` runs the Data Health checks on invented characters in a headless Chrome or Chromium.

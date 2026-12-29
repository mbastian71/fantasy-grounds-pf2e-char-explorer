# Fantasy Grounds PF2e Character Explorer

A single-file, browser-based viewer for **Fantasy Grounds** character exports,
built specifically for the **Pathfinder Second Edition _Remastered_** ruleset.
Drop (or auto-load) the `.xml` file that Fantasy Grounds produces and it renders a
clean, searchable character sheet — then goes further, cross-checking the numbers
and flagging things that look off.

Everything runs locally in your browser. Nothing is uploaded anywhere.

## What it does

- **Displays everything in the XML.** The full character is laid out in readable
  sections: ability scores, defenses (AC / saves / HP), active effects, weapons,
  skills, exploration & other activities, proficiencies, spell statistics and spell
  lists, class features, feats, languages, senses, hero points, currency, the full
  equipment breakdown (worn / carried / by container / not carried, with invested-item
  tracking), notes, and buffs & consumables.
- **Inline rules links.** Spell, feat, and item names are linked to their full rules
  text — hover or tap a dotted-underlined name to read the whole thing without leaving
  the sheet.
- **Advanced search & filtering.** A global search box scans every tab at once,
  Data Health included, and
  each tab (spells, feats, equipment, …) has its own filter bar with structured
  filters — by trait, save, rank, duration, gear type, and free text — so you can
  answer "which of my spells need a Reflex save?" in a couple of clicks.
- **A "Data Health" report** that looks for mistakes on the sheet, sorted by how sure it is:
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

  These checks need no rules data. That also means they can't judge feats, prerequisites or
  choices per level; see the next point.
- **Party overview** for GMs: load several characters and click **Party overview**. One line per
  character with class, level, AC, HP and the number of findings; a number opens that character's
  Data Health.
- **With rules data (optional).** Opened through `pf2e-mcp-web`, a command of
  [pf2e-mcp](https://github.com/mbastian71/pf2e-mcp#without-an-ai), Data Health also compares the
  sheet with the rules: feats whose level or prerequisites don't fit, entries older than the
  current module or from before the Remaster. A **Rules** tab looks up spells, feats and items,
  and the spells of staves and wands open right there. It runs on your own computer, without an
  AI. To judge a whole build, let an AI assistant audit the export with the same project.
- **Automation helper.** A guided builder writes Fantasy Grounds effect/automation
  strings for you — skill, save, AC, initiative, attack, damage, spell-DC and
  resistance bonuses, plus speed, senses and HP — with a live preview of the exact
  string. Edit an item's automation, then download the modified `.xml` to re-import into
  Fantasy Grounds. Don't add automation for a bonus you already typed in: it would count twice.
- **View or export.** Read it in the browser, flip to raw Markdown, or download the
  sheet as `.md` / the (optionally edited) `.xml`.

## Usage

Open `char_explorer.html` and load a character one of these ways:

- **Drag and drop** a Fantasy Grounds `.xml` export onto the page (several at once
  is fine, and so is one file with several characters), or click **Browse file…**.
- **From an `exports/` folder** — put your exports in a folder named `exports/` next
  to the HTML file:
  - Served over http (e.g. `python -m http.server`, then open `http://localhost:8000/char_explorer.html`),
    the tool auto-discovers valid characters in `exports/` and opens the first one.
  - Through `pf2e-mcp-web /path/to/char_explorer.html`: the same, plus the rules data.
  - Opened directly as a `file://` double-click, click **Select character XML files…**
    and pick the files from the folder.

To export from Fantasy Grounds: open the **Characters** list, right-click your
character and choose **Export** (or use `/exportchar` in chat). For the whole party, `/exportchar` without
a name writes all characters of the campaign into one file.

> The `exports/` folder is git-ignored, so your character files stay local. The one exception is
> `exports/Tevok.xml`, the sample character.

## Tip: signature spells (spontaneous casters)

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

## Tip: naming tags (optional)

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

## Tip: popups for spells on items (optional)

Fantasy Grounds only exports rules text for spells in a character's own spell lists, so
most spells on a staff or wand have no popup and link to Archives of Nethys instead. If
you have Fantasy Grounds and its PF2 modules on the same machine, run:

```
python3 tools/build_spell_library.py
```

This writes `exports/spell_library.json`, which the explorer loads by itself when served
over http. If you open the page as a `file://`, pick the file along with your character.
The file is git-ignored because it copies your module content, so please don't publish it.

## Caveats — please read

- **This is purely vibe-coded**, for personal use. Only the Data Health checks have tests:
  `python3 tests/run.py` runs them on invented characters in a headless Chrome or Chromium.
- **Pathfinder 2e Remastered only.** It targets the Pathfinder Second Edition
  *Remastered* ruleset and assumes that data shape. Other systems and pre-Remaster
  content are not supported.
- **Tested against a narrow slice of characters.** It was built around the party in
  my current campaign — Paizo's *Strength of Thousands* Adventure Path — so classes,
  archetypes, and options outside that group are likely to render incorrectly or be
  missing entirely.

Contributions, fixes, and bug reports for other classes/content are welcome.

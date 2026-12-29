# Fantasy Grounds PF2e Character Explorer

Shows Pathfinder 2e (Remaster) characters from **Fantasy Grounds** in your browser and finds mistakes on the sheet. One HTML file, nothing to install, and your
characters stay on your computer.

## Start

1. Download [`char_explorer.html`](https://github.com/mbastian71/fantasy-grounds-pf2e-char-explorer/blob/main/char_explorer.html) (the download button at the top
   right of the file) and open it in a browser. It needs an internet connection for two small display libraries.
2. In Fantasy Grounds, type `/exportchar Alice` in chat. Without a name, all characters of the campaign go into one file.
3. Drop the `.xml` file onto the page. Several files at once are fine.

## What you get

- **Data Health:** what is certainly **wrong**, what to **check**, and known mistakes in the Fantasy Grounds modules.
  [Character Fixes](https://github.com/mbastian71/fg-pf2e-character-fixes) corrects the last kind in Fantasy Grounds with `/fix`.
- **Party overview** for GMs: with several characters loaded, one line each with class, level, AC, HP and the number of findings. Click a number to see them.
- **The whole sheet**, with rules text when you hover over or tap a name, a search over all tabs, and filters, for example "which spells need a Reflex save?".
- **Export** as Markdown, or as `.xml` with automation you edited here.

## With rules data (optional)

[pf2e-mcp](https://github.com/mbastian71/pf2e-mcp#without-an-ai) puts the rules behind the page, without an AI. Data Health then also finds feats that don't fit
and entries that are outdated, and a **Rules** tab looks up spells, feats and items. It runs on your own computer.

## An `exports/` folder (optional)

If the page is opened through a local web server (`python3 -m http.server`, then `http://localhost:8000/char_explorer.html`) or through pf2e-mcp, it loads all
characters from the folder `exports/` next to it. Git ignores that folder, except for the sample character `exports/Tevok.xml`.

## Good to know

- It was vibe-coded for one group that plays *Strength of Thousands*. Other classes and archetypes may show up incomplete. Reports are welcome.
- Only Remaster characters are supported.
- **Signature spells** have no marker in Fantasy Grounds. The page reads them from
  [Heightened Cast](https://github.com/mbastian71/fg-pf2e-player-extensions), or from the way you list them:
  [Signature spells and naming tags](docs/TIPS.md#signature-spells-spontaneous-casters).

More in [tips and details](docs/TIPS.md): naming tags, popups for spells on staves and wands, all checks, tests.

---
name: reference-list-style
description: Add or restyle `## References` sections in the suanPan manual using the repository's numbered DOI/ISBN/title convention. Use when a page cites papers or books, or when a reference list mixes author-year prose with identifiers.
---

# Reference list style

Reference lists in `docs/` are numbered lists with one source per line.
An identifier, when one exists, is the link text and appears first.

## Entry forms

- Journal or conference paper: `1. [10.1061/JSFEAQ.0001458](https://doi.org/10.1061/JSFEAQ.0001458)`.
- Book with an ISBN: `1. [ISBN 978-0-486-41181-1](https://search.worldcat.org/search?q=bn:9780486411811)`.
  Keep the hyphens in the visible ISBN and remove them from the `bn:` query.
- Book without an ISBN: `1. [Thin-Walled Elastic Beams](https://search.worldcat.org/search?q=ti:Thin-Walled+Elastic+Beams)`.
  Join title words with `+` in the `ti:` query.
- Report or thesis without an identifier: a plain title, for example `1. On the Generalised Stress-Strain Behaviour of 'Wet' Clay`.
- Internal manual links follow the external sources and show only the page name: `1. [DuncanSelig](../../Library/Material/Material2D/DuncanSelig.md)`.
  Do not add qualifiers such as "material documentation" to the link text.

Author names, journal names, years and a `doi:` prefix do not belong in the list.
Put such detail in the page prose if it matters.
See `docs/Library/Element/Beam/Beam.md` and `docs/Library/Material/Material3D/Clay/CamClay/ExpCC.md` for representative lists.

## Procedure

1. Locate every `## References` section on the target page.
2. Replace author-year citations with a bare DOI link, keeping the published identifier verbatim.
3. Convert book entries to the WorldCat `bn:` or `ti:` form, or leave an untitled report as a plain title.
4. Remove `doi:` from link text.
5. List external sources first, then internal manual links.
6. Do not wrap entries; keep one source on one line.

## Verify

```bash
git diff --check
grep -rn '\[doi:' docs --include='*.md'
```

The `grep` must return nothing.
Check that each DOI in the link text matches its URL, and that every relative manual link still resolves to an existing page.

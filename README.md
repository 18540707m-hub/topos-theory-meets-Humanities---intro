# Dante’s Comedy, Read in Layers

A small, mobile-friendly interactive introduction to category theory and the humanities, built around character relations in Dante Alighieri’s *Divine Comedy*.

## Run it

Open index.html in a browser. The app has no build step, server, framework, or external dependencies. To publish it with GitHub Pages, enable Pages for the main branch and the repository root.

## What it demonstrates

Choose one of three episodes:

1. **The rescue chain** — Lucia, Beatrice, Virgil, and Dante (*Inferno* I–II).
2. **The guide changes** — Virgil, Dante, and Beatrice (*Inferno* I; *Purgatorio* XXX–XXXI).
3. **An encounter shaped by a guide** — Virgil, Dante, and Francesca (*Inferno* V).

Each episode moves through three levels:

- **Social map:** characters are objects; labeled, directed arrows record actions and relations.
- **2-cells:** two paths with the same source and target are compared. The longer route is textual mediation; a dotted arrow is an analytical summary of that route.
- **3-cells:** two interpretations of the same path comparison are themselves compared. The boundary is made explicit as α : f ⇒ g, β : f ⇒ g, and Ξ : α ⇒ β.

There are multiple 2-cell and 3-cell demonstrations across the episodes. Short quotations come from Henry Wadsworth Longfellow’s 19th-century English translation, with canto and line references in the app.

## Mathematical scope

The examples are constructed as a teaching model of higher categorical structure. The dotted summaries and interpretive 2-cells are analytical choices, not claims that Dante’s text names or asserts mathematical cells. In particular, this app is **not** itself a Grothendieck topos or an ∞-topos. A next step toward a topos-theoretic account would define contexts (for example, cantos or realms), local relational data over those contexts, and explicit restriction/gluing rules for how interpretations agree across them.

## Sources

- Dante Alighieri, *Inferno*, trans. Henry Wadsworth Longfellow, [Project Gutenberg](https://www.gutenberg.org/files/1001/1001-h/1001-h.htm)
- Dante Alighieri, *Purgatorio*, trans. Henry Wadsworth Longfellow, [Project Gutenberg](https://www.gutenberg.org/files/1996/1996-h/1996-h.htm)
- Dante Alighieri, *Paradiso*, trans. Henry Wadsworth Longfellow, [Project Gutenberg](https://www.gutenberg.org/files/1997/1997-h/1997-h.htm)
- [Princeton Dante Project: Inferno I summary](https://dante.princeton.edu/cgi-bin/dante/DispSummaryByTitOrId.pl?INP_TITLE=S+Inf+I)
- [Princeton Dante Project: Inferno II summary](https://dante.princeton.edu/cgi-bin/dante/DispSummaryByTitOrId.pl?INP_TITLE=S+Inf+II)

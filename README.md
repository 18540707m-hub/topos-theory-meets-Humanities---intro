# From Dante’s Characters to a Topos

A staged, interactive introduction to category theory, higher categorical structure, and the humanities, using selected episodes from Dante Alighieri’s *Divine Comedy*.

## Published app

https://18540707m-hub.github.io/topos-theory-meets-Humanities---intro/

The single-page app is in index.html. It has no build step or external JavaScript dependencies. GitHub Pages deploys from the main branch through the workflow in .github/workflows/pages.yml.

## Guided construction

The app walks through ten stages:

0. Choose textual contexts and define the question.
1. Select characters from three Paradiso episodes and three Inferno episodes.
2. Add directed relations to Dante and other characters; switch among the six interactive maps.
3. Compare parallel routes with two 2-cells and a 3-cell in each episode.
4. Create a strict, static “unique guide” field that fails to match across Hell and Heaven.
5. Refine the overlap to retain Dante as the pilgrim while indexing guide identity by canto and realm.
6. Glue two compatible episode maps within Heaven and two within Hell.
7. Glue the realm structures through their shared narrator while retaining context-specific relations.
8. State the site, local higher relational data, restriction maps, and descent rule.
9. Summarize the construction and the formal work still needed.

Episode windows used:

- **Paradiso III:** Piccarda and Constance; vows, freedom, and peace.
- **Paradiso XVII:** Cacciaguida; prophecy, exile, and poetic responsibility.
- **Paradiso XXXIII:** Bernard, Mary, and Dante’s final vision.
- **Inferno V:** Virgil, Dante, Francesca, and Paolo; guided testimony, memory, and the listener.
- **Inferno XV:** Dante, Virgil, and Brunetto; teaching, memory, and exile.
- **Inferno XXVI:** Dante, Virgil, Ulysses, and the crew; identification, persuasion, and the voyage.

## Categorical model and caveats

Characters (and, where useful, events such as remembered teaching) are objects. Text-grounded actions are directed arrows. In each episode, the app proposes a mediated path f and a compressed summary g, then displays two interpretive 2-cells α, β : f ⇒ g and a proposed 3-cell Ξ : α ⇒ β. These are explicit teaching-model choices based on the narrative; Dante’s poem does not itself assert mathematical cells.

The Heaven/Hell failure uses a deliberately rigid overlap: one timeless, unique guide for Dante. Inferno V assigns Virgil, while Paradiso XVII assigns Beatrice, so the restrictions disagree. That is a failure of this chosen model, not a theorem that Heaven and Hell cannot glue. Refining the overlap to Dante’s shared role as pilgrim and indexing guide relations by canto allows compatible local structures to glue while preserving their differences.

The app presents a finite topos-building prototype rather than a completed Grothendieck topos or ∞-topos. A full construction still needs a precisely defined category of contexts, a Grothendieck topology and covers, functorial restriction maps for the character-and-cell data, and a verified sheaf/descent condition. An ∞-topos version would additionally require ∞-categorical values and coherent higher descent.

## Primary text

Quotations are from Henry Wadsworth Longfellow’s 19th-century English translation:

- [Inferno · Project Gutenberg](https://www.gutenberg.org/files/1001/1001-h/1001-h.htm)
- [Paradiso · Project Gutenberg](https://www.gutenberg.org/files/1003/1003-h/1003-h.htm)

Canto and line references are included with quotations in the app.

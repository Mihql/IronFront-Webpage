# Iron Front landing page

Open [index.html](index.html) in a browser. Keep it beside [style.css](style.css) and outpost.webp. The page runs offline. A local copy of the art keeps this project independent, so future artwork changes need to be copied over manually.

## Try one change at a time

1. Edit the sentence inside `<p class="intro">`. Save and refresh. HTML controls what the reader sees.
2. In the CSS, change `--gold` to `#98d6b8`. Find each use of `var(--gold)` and predict what will change before refreshing.
3. Follow `href="#game"` to `id="game"`. Tab to the link and press Enter. The browser handles this jump without JavaScript. Keep the two names in sync.
4. Resize below 700 pixels. The three steps stack because the media query replaces three grid columns with one. Try changing the breakpoint to 800px and compare at 750px.

## Your first API exercise

Keep the page static while you practice in a separate Python environment.

- Define a Pydantic model for a chapter with a positive integer ID and a nonempty title. Try an empty title to check validation.
- Create a FastAPI route for `GET /chapters/{id}` using an integer path parameter. Return one sample chapter for ID 1.
- Raise `HTTPException` with status 404 and a helpful detail for a missing chapter.

Test ID 1 (200), ID 99 (404) and a word instead of an integer (422 with FastAPI's default validation). Explain why a missing record and an invalid input have different outcomes before starting game development.

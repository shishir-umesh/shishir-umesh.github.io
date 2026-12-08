# shishir-umesh.github.io

Personal website of Shishir Umesh, served by GitHub Pages.

The landing page is a "balance slider": one brain and one name drawn two ways, with a seam you can drag.
The left brain (education, work, technical projects) is a navy blueprint; the right brain (photography,
painting, film-making) is paint on paper.

## Structure

- `index.html`: the landing page.
- `css/styles.css`: design tokens and the landing page layout (desktop, tablet, phone).
- `js/balance.js`: the slider. Without it the seam stays in the middle and the page still works.
- `assets/`: the two brain illustrations and the favicon.
- `left/`, `right/`: placeholder pages for each half.

There is no build step. Open `index.html` in a browser, or run `python3 -m http.server` in this folder.

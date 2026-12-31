# Palanga parking map

[Open the parking map](https://mdonatas.github.io/palanga/) or open `docs/index.html` directly in a browser for offline use. External links require internet access.

The map opens in Lithuanian. Use **LT / EN** in the header to switch languages without losing your selection. The browser remembers your choice when local storage is available. Search accepts both Lithuanian and English landmark names, with or without Lithuanian diacritics.

## Build and publish

Edit interface text in `src/labels.json`. The Lithuanian translations of geographic labels and parking descriptions in `src/locations.lt.json` use the original English text as keys. Street names and addresses stay in Lithuanian.

Edit the interface and seasonal pricing in `src/map.html`. After any source changes, run `python3 build.py` to regenerate `docs/index.html`. The build uses only the Python standard library and embeds `src/data.json` and both translation files.

GitHub Pages uses **Deploy from a branch** with `main` and `/docs`. Include the rebuilt `docs/index.html` when pushing changes to `main`. The empty `docs/.nojekyll` file tells Pages to serve the map as built.

## Geographic data

The map uses the 29 December 2026 snapshot of [OpenStreetMap](https://www.openstreetmap.org/copyright) data, © OpenStreetMap contributors, under ODbL 1.0. The in-map guide links to the municipal rules and other sources.

To change parking geometry, edit `geodata/generate.py`. With Shapely 2.0.7 and NumPy 2.0.2 installed, run `python3 geodata/generate.py` to regenerate `src/data.json`, then run `python3 build.py`. The generator uses lot indices tied to the bundled extracts. Review them before replacing those files.

## Optional browser checks

With Playwright and Chromium installed, run `node check.cjs` to test the offline map, seasonal rules, search and responsive layout. Set `CHROMIUM_PATH` to use a specific Chromium executable.

# Palanga parking map

Open `outputs/palanga-parking.html` directly in a browser. This single file works offline. External links require internet access.

Edit the interface and seasonal pricing in `src/map.html`, then run `python3 build.py`. The build uses only the Python standard library and embeds `src/data.json`.

## Geographic data

The map uses the 29 December 2026 snapshot of [OpenStreetMap](https://www.openstreetmap.org/copyright) data, © OpenStreetMap contributors, under ODbL 1.0. The in-map guide links to the municipal rules and other sources.

To change parking geometry, edit `geodata/generate.py`. With Shapely 2.0.7 and NumPy 2.0.2 installed, run `python3 geodata/generate.py` to regenerate `src/data.json`, then run `python3 build.py`. The generator uses lot indices tied to the bundled extracts. Review them before replacing those files.

## Optional browser checks

With Playwright and Chromium installed, run `node check.cjs` to test the offline map, seasonal rules, search and responsive layout. Set `CHROMIUM_PATH` to use a specific Chromium executable.

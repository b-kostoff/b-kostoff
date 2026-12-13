# Kalamazoo Cab Rush

An arcade taxi game on the real road network of Kalamazoo County, Michigan.

- **Shift mode:** pick up hailing passengers, follow the GPS arrow to their landmark, beat the clock.
- **Free roam:** no clock. Explore the county and find all 43 landmarks.

Open `index.html` through a local web server (for example `python3 -m http.server`) because it loads `data/*.json`.

## Data

Roads, buildings, parks and water come from the Overture Maps Foundation release 2026-11-18.0, which is built mostly on
OpenStreetMap (© OpenStreetMap contributors, ODbL). `prep_data.py` turns the downloaded GeoParquet extracts into the
compact JSON files in `data/`.

# Malaysia Strategy Atlas

An offline, strategy-themed map of Malaysia’s 13 states and three federal
territories. Open **index.html** directly in a web browser. The map, Explorer
and state profiles all work offline. There are no runtime dependencies.

- **Gold** maps preliminary 2025 real GDP, in RM billion at constant 2015 prices.
- **Population** uses 2025 mid-year estimates. **Output per resident** divides
  real GDP by this population and is distinct from DOSM nominal GDP per capita.
- **Growth** compares preliminary 2025 with revised 2024 GDP.
- **District titles** use the largest positive percentage-point gap between a
  sector’s regional GDP share and its GDP-weighted share across the 16 mapped
  regions. Import duties are outside the five named sectors. Supra is excluded.
- **Hex overlay** is an approximately 25 km display grid (flat-to-flat) near
  the equator on a simple longitude/latitude projection. It carries no cell-level
  estimates. State colours use a square-root stretch between the observed extremes.
- **Explorer** links a two-metric scatter plot and ranked table to the map.

## Rebuild

Run `python build.py` with Python 3. The script downloads missing data to
`data/`, joins 2025 GDP and population in SQLite, validates the 16-region
match, and embeds geometry and metrics in a standalone HTML file.
Use `python build.py --refresh` to replace cached source files. Upstream CSVs
can be revised, so the included HTML is the built snapshot.
For GitHub Pages, publish the repository root containing `index.html`.

## Data sources

- [DOSM real GDP CSV and catalogue](https://data.gov.my/data-catalogue/gdp_state_real_supply)
  (CC BY 4.0). The catalogue still describes Putrajaya as combined with Kuala
  Lumpur, while the CSV and the [2025 release, Table A18](https://www.dosm.gov.my/uploads/release-content/file_20260701133631.pdf)
  report them separately. This atlas follows the table and CSV.
- [DOSM population estimates](https://open.dosm.gov.my/data-catalogue/population_state)
  (CC BY 4.0). Uses all ages, sexes and ethnicities.
- [geoBoundaries Malaysia ADM1](https://www.geoboundaries.org/api/current/gbOpen/MYS/ADM1/),
  © OpenStreetMap contributors, [ODbL 1.0](https://www.openstreetmap.org/copyright).
  Simplified 2017 boundaries, reprojected and rounded for display. The exact source
  snapshot is pinned in `build.py`; the unchanged GeoJSON is included in `data/`.

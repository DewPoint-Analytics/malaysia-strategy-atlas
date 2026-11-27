<h1 align="center">Malaysia Strategy Atlas</h1>

<p align="center"><em>Malaysia rolled a strategy map. DOSM brought the stats.</em></p>

<p align="center">
  <img src="https://thumb.wikimedia.org/wikipedia/commons/thumb/9/9b/Kuala_Lumpur_skyline_and_Petronas_Twin_Towers_night_view_from_Kampung_Baru.jpg_01.jpg/960px-Kuala_Lumpur_skyline_and_Petronas_Twin_Towers_night_view_from_Kampung_Baru.jpg_01.jpg" width="600" alt="Petronas Twin Towers and the Kuala Lumpur skyline at night, viewed from Kampung Baru">
  <br><sub>Kuala Lumpur at night, seen from Kampung Baru</sub>
</p>

<p align="center">
  <a href="#explore-the-atlas">Explore the atlas</a> ·
  <a href="#what-the-map-measures">Map metrics</a> ·
  <a href="#how-it-works">Behind the build</a>
</p>

An interactive atlas of Malaysia’s **13 states and three federal territories**. It takes a cue from strategy games and uses real DOSM data to let you compare economic output, population, growth, and industry specialisation across the country.

## A look at Malaysia

From the shophouses of George Town to the longhouses of Sarawak, the atlas spans places with very different histories and landscapes. Here are a few of the places, traditions, and flavours behind the map.

<table>
<tr>
  <td align="center"><img src="https://upload.wikimedia.org/wikipedia/commons/b/b7/Penang_shophouses%2C_Magazine_Road%2C_George_Town.jpg" width="320" alt="Straits Eclectic shophouses on Magazine Road in George Town"><br><strong>George Town, Pulau Pinang</strong></td>
  <td align="center"><img src="https://thumb.wikimedia.org/wikipedia/commons/thumb/f/f7/Mt_Kinabalu_Sabah_Borneo.jpg/960px-Mt_Kinabalu_Sabah_Borneo.jpg" width="320" alt="Mount Kinabalu at sunrise, viewed from Kundasang in Sabah"><br><strong>Mount Kinabalu, Sabah</strong></td>
</tr>
<tr>
  <td align="center"><img src="https://thumb.wikimedia.org/wikipedia/commons/thumb/a/ac/Traditional_Longhouse.jpg/960px-Traditional_Longhouse.jpg" width="320" alt="Traditional longhouse in Sarawak"><br><strong>Longhouse, Sarawak</strong></td>
  <td align="center"><img src="https://upload.wikimedia.org/wikipedia/commons/4/4c/Malaysian_Nasi_Lemak.jpg" width="320" alt="A serving of Malaysian nasi lemak"><br><strong>Nasi lemak</strong></td>
</tr>
</table>

## Explore the atlas

Open `index.html` in any modern browser. The map, state profiles, and Explorer work offline and require no installation.

1. **Pick a lens.** Switch between Gold (real GDP), Population, Growth, and Output per Resident. Toggle the hex overlay to change the map’s appearance.
2. **Choose a region.** See its economic profile, sector shares, and strategy-style district title. All 16 regions are selectable from the dropdown.
3. **Open the Explorer.** Pick two measures for the scatter plot. Select a point or table row to highlight the corresponding region on the map.

**Try this first.** Compare Pulau Pinang and Selangor. Start with **Gold**, then switch to **Output per Resident** and see how their rankings change.

## What the map measures

| Feature | Definition |
| --- | --- |
| Gold | Preliminary 2025 real GDP in RM billion at constant 2015 prices |
| Population | 2025 mid-year population estimate |
| Growth | Percentage change in real GDP from revised 2024 to preliminary 2025 |
| Output per resident | Real GDP divided by the 2025 population, expressed in RM at constant 2015 prices |
| District title | The sector with the largest positive percentage-point gap between its share of regional GDP and its GDP-weighted share across all 16 mapped regions |

The approximately 25 km hex overlay is visual. Economic values apply to whole states or federal territories. The district calculation uses five named sectors and excludes import duties from the sector candidates. DOSM’s geographically unallocated **Supra** GDP is outside the regional comparison.

## How it works

Python loads DOSM CSVs into SQLite. SQL joins economic and population records and calculates the map metrics. Python matches the resulting records to the boundary data, validates coverage of all 16 regions, and embeds the SVG paths and metrics in a standalone HTML page. The interface uses vanilla JavaScript and SVG.

| Path | Purpose |
| --- | --- |
| `index.html` | Generated atlas, ready to open or publish |
| `build.py` | Data download, validation, and HTML build |
| `src/metrics.sql` | SQLite transformation and metric calculations |
| `src/atlas.html` | Interface template |
| `data/` | Source CSVs and boundary GeoJSON |

### Rebuild locally

Run this from the repository root with Python 3.

```bash
python build.py
```

The build downloads missing inputs. Run `python build.py --refresh` to redownload the upstream files. Those files can be revised, so the committed HTML represents a specific build snapshot.

### Publish with GitHub Pages

In **Settings → Pages**, select **Deploy from a branch**, then choose **main** and **/(root)**. Keep the generated `index.html` in the repository root.

## Data and attribution

- **Real GDP** from DOSM, CC BY 4.0. The source CSV and the 2025 release report Putrajaya separately from Kuala Lumpur. The atlas follows those published values. [GDP dataset](https://data.gov.my/data-catalogue/gdp_state_real_supply) · [DOSM 2025 release, Table A18](https://www.dosm.gov.my/uploads/release-content/file_20260701133631.pdf)
- **Population** from DOSM, CC BY 4.0. The atlas uses totals across sexes, ages, and ethnicities. [Population dataset](https://open.dosm.gov.my/data-catalogue/population_state)
- **Boundaries** from geoBoundaries Malaysia ADM1, © OpenStreetMap contributors, ODbL 1.0. The build pins a simplified 2017 boundary snapshot and transforms its coordinates for display. [Boundary metadata](https://www.geoboundaries.org/api/current/gbOpen/MYS/ADM1/) · [Attribution and licence](https://www.openstreetmap.org/copyright)

## Photo credits

- **Kuala Lumpur** by ELIZABETH XIONG. [Original photo](https://commons.wikimedia.org/wiki/File:Kuala_Lumpur_skyline_and_Petronas_Twin_Towers_night_view_from_Kampung_Baru.jpg_01.jpg) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- **George Town, Pulau Pinang** by Vnonymous. [Original photo](https://commons.wikimedia.org/wiki/File:Penang_shophouses%2C_Magazine_Road%2C_George_Town.jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- **Mount Kinabalu, Sabah** by kallerna. [Original photo](https://commons.wikimedia.org/wiki/File:Mt_Kinabalu_Sabah_Borneo.jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- **Longhouse, Sarawak** by Nada El Houri. [Original photo](https://commons.wikimedia.org/wiki/File:Traditional_Longhouse.jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- **Nasi lemak** by Foodi-elaine. [Original photo](https://commons.wikimedia.org/wiki/File:Malaysian_Nasi_Lemak.jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

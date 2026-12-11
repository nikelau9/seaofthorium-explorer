# seaofthorium-explorer

[![Tests](https://github.com/nikelau9/seaofthorium-explorer/actions/workflows/tests.yml/badge.svg)](https://github.com/nikelau9/seaofthorium-explorer/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12-blue)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

A Python package and command-line tool to download, combine and filter
thorium-234 (Th-234) ocean data from the global
[Sea of Thorium](https://www.seaofthorium.com) repository, hosted by the
University of Seville and the Woods Hole Oceanographic Institution.

Choose an ocean, a range of years and/or a latitude–longitude box, and get a
single Excel or CSV file with every matching measurement.

## Installation

You need Python 3.10 or newer and Git.

**Just use the tool:**

```bash
pip install git+https://github.com/nikelau9/seaofthorium-explorer
```

**Work on the code** (recommended in its own environment):

```bash
git clone https://github.com/nikelau9/seaofthorium-explorer.git
cd seaofthorium-explorer
conda create -n sot -c conda-forge python=3.12 pip
conda activate sot
pip install -e ".[dev]"
pytest
```

## Usage

### Command line

```bash
# All Southern Ocean data
sot-download --ocean southern -o data/th234_southern.xlsx

# Atlantic Ocean, from 2000 to 2020
sot-download --ocean atlantic --from 2000 --to 2020 -o data/th234_atlantic.csv

# A latitude-longitude box (here, the Mediterranean Sea)
sot-download --lat-min 30 --lat-max 46 --lon-min -6 --lon-max 36 -o data/th234_med.xlsx

# Quick test with only the first 10 datasets
sot-download --ocean pacific --max-id 10 -o data/test.csv
```

| Option | Filter | Default |
| --- | --- | --- |
| `--ocean` | `atlantic`, `pacific`, `indian`, `southern` or `arctic` | all oceans |
| `--from`, `--to` | sampling years | 1960, 2100 |
| `--lat-min`, `--lat-max` | latitude in decimal degrees (south is negative) | -90, 90 |
| `--lon-min`, `--lon-max` | longitude in decimal degrees (west is negative) | -180, 180 |
| `--max-id` | only look at datasets 1 to N | 261 (all) |
| `-o`, `--output` | output file, `.xlsx` or `.csv` | **required** |

Run `sot-download --help` to see all options.

### Python

```python
from seaofthorium_explorer.query import ThoriumQuery
from seaofthorium_explorer.search import search
from seaofthorium_explorer.save import save_table

query = ThoriumQuery(ocean="southern", start_year=2000)
df = search(query)  # a pandas DataFrame
save_table(df, "data/th234_southern_2000s.xlsx")
```

## Output columns

| Column | Description | Units |
| --- | --- | --- |
| `dataset_id` | dataset number in Sea of Thorium | |
| `cruise`, `station` | cruise and station identifiers | |
| `lat`, `lon` | position | decimal degrees |
| `year`, `month`, `day`, `date` | sampling date | |
| `depth_m` | sampling depth | m |
| `u238`, `u238_unc` | uranium-238 activity and uncertainty | dpm/L |
| `th234_total`, `th234_total_unc` | total thorium-234 activity and uncertainty | dpm/L |
| `ocean` | ocean, from the dataset metadata | |

Missing values, written as `-999` in the original files, are left empty.

## How it works

1. **Download** each dataset Excel file once to `data/raw/` (a local cache).
2. **Load** the `data` sheet, keep the useful columns and add the ocean from
   the `metadata` sheet.
3. **Combine** all datasets in one table.
4. **Filter** by ocean, years and latitude–longitude box.
5. **Save** the result to Excel or CSV.

## Responsible use

- Files are downloaded only once and kept in `data/raw/`, so later searches
  are instant and do not contact the server again.
- The tool waits one second between downloads. The first full download
  (261 datasets) takes about five minutes.
- Downloaded data are not stored in this repository (`data/` is in
  `.gitignore`).

## Data source and citation

The data belong to the Th-234 global repository hosted by
[Sea of Thorium](https://www.seaofthorium.com). If you use them, please
acknowledge it as the website requests, for example:

> Th-234 data used in this work were obtained from the Th-234 global
> repository hosted in Sea of Thorium web site.

and cite the data paper:

> Ceballos-Romero, E., Buesseler, K. O. and Villa-Alfageme, M. (2022).
> Revisiting five decades of 234Th data: a comprehensive global oceanic
> compilation. *Earth System Science Data*, 14,
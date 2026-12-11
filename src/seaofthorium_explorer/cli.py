"""Command-line interface to search Sea of Thorium data."""

import argparse
import sys

from seaofthorium_explorer.download import SotDownloadError
from seaofthorium_explorer.query import ThoriumQuery
from seaofthorium_explorer.save import save_table
from seaofthorium_explorer.search import LAST_DATASET_ID, search


def build_parser() -> argparse.ArgumentParser:
    """Create the parser for the command-line options."""
    parser = argparse.ArgumentParser(
        prog="sot-download",
        description="Search Th-234 data from the Sea of Thorium repository.",
    )
    parser.add_argument(
        "--ocean", help="atlantic, pacific, indian, southern or arctic"
    )
    parser.add_argument(
        "--from",
        dest="start_year",
        type=int,
        default=1960,
        help="default: 1960",
    )
    parser.add_argument(
        "--to", dest="end_year", type=int, default=2100, help="default: 2100"
    )
    parser.add_argument(
        "--lat-min", type=float, default=-90, help="default: -90"
    )
    parser.add_argument(
        "--lat-max", type=float, default=90, help="default: 90"
    )
    parser.add_argument(
        "--lon-min", type=float, default=-180, help="default: -180"
    )
    parser.add_argument(
        "--lon-max", type=float, default=180, help="default: 180"
    )
    parser.add_argument(
        "--max-id",
        type=int,
        default=LAST_DATASET_ID,
        help=f"last dataset to download, default: {LAST_DATASET_ID}",
    )
    parser.add_argument(
        "-o", "--output", required=True, help="output file, .csv or .xlsx"
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """Run the command-line tool and return the exit code."""
    args = build_parser().parse_args(argv)

    try:
        query = ThoriumQuery(
            ocean=args.ocean,
            start_year=args.start_year,
            end_year=args.end_year,
            lat_min=args.lat_min,
            lat_max=args.lat_max,
            lon_min=args.lon_min,
            lon_max=args.lon_max,
        )
        df = search(query, dataset_ids=range(1, args.max_id + 1))
        path = save_table(df, args.output)
    except (ValueError, SotDownloadError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print(f"Saved {len(df)} measurements to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

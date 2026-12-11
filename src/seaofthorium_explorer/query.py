"""Build and validate search filters for Sea of Thorium data."""


class ThoriumQuery:
    """Search filters for Th-234 data: ocean, years and a lat/lon box."""

    OCEANS = ("atlantic", "pacific", "indian", "southern", "arctic")

    def __init__(
        self,
        *,
        ocean: str | None = None,
        start_year: int = 1960,
        end_year: int = 2100,
        lat_min: float = -90,
        lat_max: float = 90,
        lon_min: float = -180,
        lon_max: float = 180,
    ) -> None:
        # Ocean is optional: None means "all oceans"
        if ocean is not None:
            ocean = ocean.strip().lower()
            if ocean not in self.OCEANS:
                raise ValueError(
                    f"Unknown ocean '{ocean}'. Choose one of: {self.OCEANS}"
                )

        # Year range must not be reversed
        if end_year < start_year:
            raise ValueError(
                f"start_year ({start_year}) must not be greater than "
                f"end_year ({end_year})"
            )

        # Latitude and longitude ranges must be valid and in order
        if not -90 <= lat_min <= lat_max <= 90:
            raise ValueError(
                "Latitude range must satisfy -90 <= lat_min <= lat_max <= 90, "
                f"got lat_min={lat_min}, lat_max={lat_max}"
            )
        if not -180 <= lon_min <= lon_max <= 180:
            raise ValueError(
                "Longitude range must satisfy -180 <= lon_min <= lon_max <= 180, "
                f"got lon_min={lon_min}, lon_max={lon_max}"
            )

        self.ocean = ocean
        self.start_year = start_year
        self.end_year = end_year
        self.lat_min = lat_min
        self.lat_max = lat_max
        self.lon_min = lon_min
        self.lon_max = lon_max

    def __repr__(self) -> str:
        """Return a string that shows how to recreate the query."""
        return (
            f"{type(self).__name__}("
            f"ocean={self.ocean!r}, "
            f"start_year={self.start_year}, end_year={self.end_year}, "
            f"lat_min={self.lat_min}, lat_max={self.lat_max}, "
            f"lon_min={self.lon_min}, lon_max={self.lon_max})"
        )

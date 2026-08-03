import os
from datetime import datetime

from bixi import Bixi
from bixi.bixi import BixiError
from mcp.server import MCPServer
from pydantic import BaseModel

mcp = MCPServer("bixi-mcp")

_bixi: Bixi | None = None


class StationResult(BaseModel):
    """A Bixi bike-share station."""

    id: str
    name: str
    lat: float
    lng: float


class RideResult(BaseModel):
    """A completed Bixi ride."""

    id: str
    start_time: datetime
    end_time: datetime
    price: float
    duration_seconds: float
    start_station_name: str
    end_station_name: str


def _client() -> Bixi:
    """Get the cached, authenticated Bixi client, logging in on first use.

    Returns:
        An authenticated Bixi client.

    Raises:
        BixiError: If BIXI_USERNAME or BIXI_PASSWORD is not set.
        BixiLoginError: If login fails.
    """
    global _bixi
    if _bixi is None:
        username = os.environ.get("BIXI_USERNAME")
        password = os.environ.get("BIXI_PASSWORD")
        if not username or not password:
            raise BixiError("BIXI_USERNAME and BIXI_PASSWORD environment variables must be set")
        _bixi = Bixi.login(username, password)
    return _bixi


@mcp.tool()
def list_stations() -> list[StationResult]:
    """List all Bixi stations currently in service.

    Returns:
        A list of stations, each with id, name, lat, and lng.
    """
    return [StationResult(id=s.id, name=s.name, lat=s.lat, lng=s.lng) for s in _client().stations()]


@mcp.tool()
def list_rides(offset: int = 0) -> list[RideResult]:
    """List the current member's ride history.

    Args:
        offset: Number of most-recent rides to skip, for pagination. Defaults to 0,
            which returns the full ride history.

    Returns:
        A list of rides, most recent first.
    """
    return [
        RideResult(
            id=r.id,
            start_time=r.start_time,
            end_time=r.end_time,
            price=r.price,
            duration_seconds=r.duration.total_seconds(),
            start_station_name=r.start_station_name,
            end_station_name=r.end_station_name,
        )
        for r in _client().rides(offset)
    ]


def main() -> None:
    """Run the Bixi MCP server over stdio."""
    mcp.run()


if __name__ == "__main__":
    main()

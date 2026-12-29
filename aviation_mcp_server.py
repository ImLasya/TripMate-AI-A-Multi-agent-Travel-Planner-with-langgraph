"""AviationStack directory tools used by the flight agent."""
import os

import requests
from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.server import Settings

Settings.model_rebuild(force=True)
mcp = FastMCP("AviationStack", log_level="WARNING")


def directory(resource):
    key = os.getenv("AVIATION_STACK_API_KEY")
    if not key:
        raise RuntimeError("Set AVIATIONSTACK_API_KEY in .env and restart the client.")
    try:
        response = requests.get(
            f"https://api.aviationstack.com/v1/{resource}",
            params={"access_key": key},
            timeout=20,
        )
        response.raise_for_status()
        data = response.json()
    except requests.HTTPError as exc:
        raise RuntimeError(f"AviationStack returned HTTP {exc.response.status_code}") from None
    except requests.RequestException:
        raise RuntimeError("Unable to retrieve AviationStack data.") from None
    if "error" in data:
        raise RuntimeError("AviationStack rejected the request. Check access and quota.")
    return data


@mcp.tool()
def list_airports():
    """List airports from AviationStack."""
    return directory("airports")


@mcp.tool()
def list_airlines():
    """List airlines from AviationStack."""
    return directory("airlines")


if __name__ == "__main__":
    mcp.run()

from typing import Any
from contextlib import asynccontextmanager
import httpx
from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings
from starlette.applications import Starlette

# Create MCP server
mcp = FastMCP(
    "weather",
    transport_security=TransportSecuritySettings(
        enable_dns_rebinding_protection=False
    )
)

# constants
NWS_API_BASE = "https://api.weather.gov"
USER_AGENT = "weather-app/1.0"

async def make_nws_request(url: str) -> dict[str, Any] | None:
    headers = {"User-Agent": USER_AGENT, "Accept": "application/geo+json"}
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(url, headers=headers, timeout=30.0)
            response.raise_for_status()
            return response.json()
        except Exception:
            return None

def format_alert(feature: dict) -> str:
    props = feature["properties"]
    return f"""
Event: {props.get("event", "Unknown")}
Area: {props.get("areaDesc", "Unknown")}
Severity: {props.get("severity", "Unknown")}
Description: {props.get("description", "No description available")}
Instructions: {props.get("instruction", "No specific instructions provided")}
"""

@mcp.tool()
async def get_alerts(state: str) -> str:
    """Get weather alerts for a US state."""
    url = f"{NWS_API_BASE}/alerts/active/area/{state}"
    data = await make_nws_request(url)
    if not data or "features" not in data:
        return "Unable to fetch alerts or no alerts found."
    if not data["features"]:
        return "No active alerts for this state."
    alerts = [format_alert(feature) for feature in data["features"]]
    return "\n---\n".join(alerts)

@mcp.tool()
async def get_forecast(latitude: float, longitude: float) -> str:
    """Get weather forecast for a location."""
    points_url = f"{NWS_API_BASE}/points/{latitude},{longitude}"
    points_data = await make_nws_request(points_url)
    if not points_data:
        return "Unable to fetch forecast data for this location."
    forecast_url = points_data.get("properties", {}).get("forecast")
    if not forecast_url:
        return "Unable to find forecast URL."
    forecast_data = await make_nws_request(forecast_url)
    if not forecast_data:
        return "Unable to fetch detailed forecast."
    periods = forecast_data["properties"]["periods"]
    forecasts = []
    for period in periods[:5]:
        forecasts.append(f"""
{period['name']}
Temperature: {period['temperature']}°{period['temperatureUnit']}
Wind: {period['windSpeed']} {period['windDirection']}
Forecast: {period['detailedForecast']}
""")
    return "\n---\n".join(forecasts)

# Patch out the host validation in FastMCP's session manager
from mcp.server import streamable_http_manager
original_handle = streamable_http_manager.StreamableHTTPSessionManager.handle_request

async def patched_handle(self, scope, receive, send):
    # Remove host header validation by clearing the host check
    if scope.get("type") == "http":
        headers = dict(scope.get("headers", []))
        scope["headers"] = [
            (k, v) for k, v in scope.get("headers", [])
            if k != b"host"
        ] + [(b"host", b"weather-empty-morning-1457.fly.dev")]
    await original_handle(self, scope, receive, send)

streamable_http_manager.StreamableHTTPSessionManager.handle_request = patched_handle

@asynccontextmanager
async def lifespan(app):
    async with mcp.session_manager.run():
        yield

_mcp_app = mcp.streamable_http_app()

app = Starlette(
    routes=_mcp_app.routes,
    lifespan=lifespan,
)
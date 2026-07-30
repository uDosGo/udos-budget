"""Route registrar for udos-budget plugin."""

from __future__ import annotations

from aiohttp import web

from .budget_manager import BudgetManager


async def handle_budget_plugin_status(_request: web.Request) -> web.Response:
    """GET /api/budget/plugin/status."""
    status = BudgetManager.get().get_status()
    return web.json_response(
        {
            "plugin": "udos-budget",
            "status": status,
        }
    )


async def handle_budget_plugin_ping(_request: web.Request) -> web.Response:
    """GET /api/budget/plugin/ping."""
    return web.json_response({"ok": True, "plugin": "udos-budget"})


def register_routes(app: web.Application) -> None:
    """Register udos-budget plugin routes."""
    app.router.add_get("/api/budget/plugin/status", handle_budget_plugin_status)
    app.router.add_get("/api/budget/plugin/ping", handle_budget_plugin_ping)

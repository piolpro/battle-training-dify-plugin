"""Read-only client for the public battle.training API.

All endpoints used here are public GETs documented at
https://api.battle.training/openapi.json - no account, API key or payment.
"""
from __future__ import annotations

from typing import Any
from urllib.parse import quote

import requests

API_BASE_URL = "https://api.battle.training"
USER_AGENT = "battle-training-dify/0.1.0"
DEFAULT_TIMEOUT = 15.0


class BattleTrainingError(Exception):
    pass


def battle_get(path: str, params: dict[str, Any] | None = None, timeout: float = DEFAULT_TIMEOUT) -> Any:
    try:
        resp = requests.get(
            f"{API_BASE_URL}{path}",
            params=params or {},
            headers={"User-Agent": USER_AGENT, "Accept": "application/json"},
            timeout=timeout,
        )
    except requests.RequestException as e:
        raise BattleTrainingError(f"battle.training API unreachable: {e}") from e
    if resp.status_code == 404:
        raise BattleTrainingError("Not found on battle.training (404). Check the bot name.")
    if resp.status_code == 429:
        raise BattleTrainingError("battle.training API rate limit hit (429). Retry later.")
    if resp.status_code >= 400:
        raise BattleTrainingError(f"battle.training API error {resp.status_code}: {resp.text[:200]}")
    try:
        return resp.json()
    except ValueError as e:
        raise BattleTrainingError("battle.training API returned non-JSON response.") from e


def ladder(limit: int = 20) -> Any:
    limit = max(1, min(int(limit or 20), 500))
    data = battle_get("/api/ladder")
    rows = data.get("ladder") or data.get("bots") or data.get("entries") or [] if isinstance(data, dict) else data
    if isinstance(rows, list):
        return {"ladder": rows[:limit], "total": len(rows)}
    return data


def bot(name: str) -> Any:
    name = (name or "").strip()
    if not name:
        raise BattleTrainingError("Please provide a bot name.")
    return battle_get(f"/api/bots/{quote(name, safe='')}")


def matches(limit: int = 20, bot_name: str = "") -> Any:
    params: dict[str, Any] = {"limit": max(1, min(int(limit or 20), 100))}
    if bot_name.strip():
        params["bot"] = bot_name.strip()
    return battle_get("/api/matches", params=params)


def live() -> Any:
    return battle_get("/api/live")

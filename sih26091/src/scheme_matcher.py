from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any

from config import SCHEMES_JSON

logger = logging.getLogger(__name__)

_NUMERIC_FIELDS = {"annual_turnover", "loan_amount", "age"}


def load_schemes(path: Path = SCHEMES_JSON) -> list[dict[str, Any]]:
    """Load scheme rules from JSON.

    Raises:
        RuntimeError: if the file is missing or malformed.
    """
    if not path.exists():
        raise RuntimeError(f"Scheme rules file not found: {path}")
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"Scheme rules file is malformed: {path} ({exc})") from exc
    if not isinstance(data, list):
        raise RuntimeError(f"Scheme rules must be a JSON array: {path}")
    return data


def _coerce_profile(profile: dict[str, Any]) -> dict[str, Any]:
    out = dict(profile)
    for field in _NUMERIC_FIELDS:
        if field in out and out[field] is not None:
            try:
                out[field] = float(out[field])
            except (TypeError, ValueError):
                out[field] = None
    return out


def _matches(rule: dict[str, Any], profile: dict[str, Any]) -> bool:
    for key, cond in rule.items():
        val = profile.get(key)
        if val is None:
            return False
        if isinstance(cond, dict):
            if "max" in cond and val > cond["max"]:
                return False
            if "min" in cond and val < cond["min"]:
                return False
            if "in" in cond and val not in cond["in"]:
                return False
        elif isinstance(cond, list):
            if val not in cond:
                return False
        elif isinstance(cond, bool):
            if val != cond:
                return False
        else:
            if val != cond:
                return False
    return True


def _explain(scheme: dict[str, Any], profile: dict[str, Any]) -> str:
    parts: list[str] = []
    for key, cond in scheme.get("eligibility", {}).items():
        val = profile.get(key)
        if isinstance(cond, bool):
            parts.append(f"{key}={val}")
        elif isinstance(cond, dict):
            if "max" in cond:
                parts.append(f"{key}={val} ≤ {cond['max']}")
            if "min" in cond:
                parts.append(f"{key}={val} ≥ {cond['min']}")
        elif isinstance(cond, list) and val in cond:
            parts.append(f"{key} ∈ {cond}")
    return "Matched on: " + ", ".join(parts) if parts else "Profile within scheme range."


def match(profile: dict[str, Any]) -> list[dict[str, Any]]:
    """Return schemes matching a user profile.

    Returns:
        List of {"name", "portal", "why", "as_of"}.
    """
    profile = _coerce_profile(profile)
    results: list[dict[str, Any]] = []
    try:
        schemes = load_schemes()
    except RuntimeError as exc:
        logger.error("%s", exc)
        return []
    for s in schemes:
        if _matches(s.get("eligibility", {}), profile):
            results.append({
                "name": s["name"],
                "portal": s.get("portal", ""),
                "why": _explain(s, profile),
                "as_of": s.get("as_of", ""),
            })
    return results

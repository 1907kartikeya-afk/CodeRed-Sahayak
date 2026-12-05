"""Module B — Rule-based financial calculators.

All public functions return a dict. They never raise on user input;
invalid input is signalled via an ``"error"`` key.
"""
from __future__ import annotations

from typing import Any


def _round(x: float) -> float:
    return round(float(x), 2)


def profit_loss(revenue: float, costs: float) -> dict[str, Any]:
    """Compute profit, margin, and status.

    Returns:
        {"revenue", "costs", "profit", "margin_pct", "status"} or {"error"}.
    """
    if revenue < 0 or costs < 0:
        return {"error": "Revenue and costs must be non-negative."}
    profit = revenue - costs
    margin = (profit / revenue * 100) if revenue > 0 else 0.0
    return {
        "revenue": _round(revenue),
        "costs": _round(costs),
        "profit": _round(profit),
        "margin_pct": _round(margin),
        "status": "profit" if profit >= 0 else "loss",
    }


def break_even(
    fixed_costs: float,
    price_per_unit: float,
    variable_cost_per_unit: float,
) -> dict[str, Any]:
    """Break-even units and revenue.

    Returns:
        {"contribution_per_unit", "break_even_units", "break_even_revenue"}
        or {"error"}.
    """
    if fixed_costs < 0 or price_per_unit < 0 or variable_cost_per_unit < 0:
        return {"error": "All inputs must be non-negative."}
    contribution = price_per_unit - variable_cost_per_unit
    if contribution <= 0:
        return {"error": "Price per unit must exceed variable cost per unit."}
    units = fixed_costs / contribution
    return {
        "contribution_per_unit": _round(contribution),
        "break_even_units": _round(units),
        "break_even_revenue": _round(units * price_per_unit),
    }


def emi(principal: float, annual_rate_pct: float, years: int) -> dict[str, Any]:
    """Equal Monthly Instalment.

    Returns:
        {"monthly_emi", "total_interest", "total_payment"} or {"error"}.
    """
    if principal < 0:
        return {"error": "Principal must be non-negative."}
    if annual_rate_pct < 0:
        return {"error": "Interest rate must be non-negative."}
    if years < 1:
        return {"error": "Tenure must be at least 1 year."}
    if principal == 0:
        return {"monthly_emi": 0.0, "total_interest": 0.0, "total_payment": 0.0}

    r = annual_rate_pct / 12 / 100
    n = years * 12
    if r == 0:
        monthly = principal / n
    else:
        monthly = principal * r * (1 + r) ** n / ((1 + r) ** n - 1)
    total_payment = monthly * n
    return {
        "monthly_emi": _round(monthly),
        "total_interest": _round(total_payment - principal),
        "total_payment": _round(total_payment),
    }


def loan_eligibility(
    monthly_income: float,
    monthly_existing_emi: float,
    annual_rate_pct: float = 12.0,
    tenure_years: int = 5,
) -> dict[str, Any]:
    """Maximum loan principal given income and existing EMI.

    Cap: total EMI ≤ 40% of monthly income.

    Returns:
        {"available_emi", "annual_rate_pct", "tenure_years",
         "eligible_principal"} or {"error"}.
    """
    if monthly_income <= 0:
        return {"error": "Monthly income must be positive."}
    if monthly_existing_emi < 0:
        return {"error": "Existing EMI cannot be negative."}
    if annual_rate_pct < 0:
        return {"error": "Interest rate must be non-negative."}
    if tenure_years < 1:
        return {"error": "Tenure must be at least 1 year."}

    cap = 0.40 * monthly_income
    available_emi = max(0.0, cap - monthly_existing_emi)
    if available_emi <= 0:
        return {
            "available_emi": 0.0,
            "annual_rate_pct": _round(annual_rate_pct),
            "tenure_years": tenure_years,
            "eligible_principal": 0.0,
            "note": "Existing obligations already exceed safe EMI cap.",
        }

    r = annual_rate_pct / 12 / 100
    n = tenure_years * 12
    if r == 0:
        principal = available_emi * n
    else:
        principal = available_emi * ((1 + r) ** n - 1) / (r * (1 + r) ** n)
    return {
        "available_emi": _round(available_emi),
        "annual_rate_pct": _round(annual_rate_pct),
        "tenure_years": tenure_years,
        "eligible_principal": _round(principal),
    }


def pricing_suggestion(
    cost_per_unit: float,
    target_margin_pct: float = 25.0,
    competitor_price: float | None = None,
) -> dict[str, Any]:
    """Cost-plus pricing with optional competitor positioning.

    Returns:
        {"cost_per_unit", "suggested_price", "target_margin_pct",
         optional "competitor_price", optional "positioning"} or {"error"}.
    """
    if cost_per_unit < 0:
        return {"error": "Cost per unit must be non-negative."}
    if target_margin_pct < 0:
        return {"error": "Target margin must be non-negative."}
    if competitor_price is not None and competitor_price < 0:
        return {"error": "Competitor price must be non-negative."}

    price = cost_per_unit * (1 + target_margin_pct / 100)
    out: dict[str, Any] = {
        "cost_per_unit": _round(cost_per_unit),
        "suggested_price": _round(price),
        "target_margin_pct": _round(target_margin_pct),
    }
    if competitor_price is not None:
        out["competitor_price"] = _round(competitor_price)
        if price < competitor_price * 0.95:
            out["positioning"] = "below market — volume play"
        elif price > competitor_price * 1.05:
            out["positioning"] = "above market — premium play"
        else:
            out["positioning"] = "at market"
    return out


def cash_flow(
    monthly_inflows: list[float],
    monthly_outflows: list[float],
) -> dict[str, Any]:
    """Net cash flow and cumulative cash position.

    Raises:
        ValueError: if list lengths differ.

    Returns:
        {"monthly_net", "cumulative", "total_net"} or {"error"}.
    """
    if len(monthly_inflows) != len(monthly_outflows):
        raise ValueError("monthly_inflows and monthly_outflows must be same length.")
    if not monthly_inflows:
        return {"error": "At least one month required."}
    if any(v < 0 for v in monthly_inflows) or any(v < 0 for v in monthly_outflows):
        return {"error": "Inflows and outflows must be non-negative."}

    net = [i - o for i, o in zip(monthly_inflows, monthly_outflows)]
    cumulative = []
    running = 0.0
    for v in net:
        running += v
        cumulative.append(_round(running))
    return {
        "monthly_net": [_round(v) for v in net],
        "cumulative": cumulative,
        "total_net": _round(sum(net)),
    }

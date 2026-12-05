def calculate_emi(principal: float, annual_rate: float, tenure_months: int) -> dict:
    """Calculate monthly EMI, total repayment, and total interest for a loan."""
    if tenure_months <= 0:
        return {"error": "tenure_months must be > 0"}
    monthly_rate = annual_rate / 12 / 100
    if monthly_rate == 0:
        emi = principal / tenure_months
    else:
        emi = principal * (monthly_rate * (1 + monthly_rate) ** tenure_months) / ((1 + monthly_rate) ** tenure_months - 1)
    total_amount = emi * tenure_months
    return {"emi": round(emi, 2), "total_amount": round(total_amount, 2), "total_interest": round(total_amount - principal, 2), "tenure_months": tenure_months}

def calculate_break_even(fixed_costs: float, price_per_unit: float, cost_per_unit: float) -> dict:
    """Calculate break-even sales units and revenue given fixed costs, price per unit, and variable cost per unit."""
    if price_per_unit <= cost_per_unit:
        return {"error": "Price must be > cost"}
    contribution = price_per_unit - cost_per_unit
    units = fixed_costs / contribution
    return {"break_even_units": round(units, 2), "break_even_revenue": round(units * price_per_unit, 2)}

def calculate_profit(revenue: float, cost_of_goods: float, fixed_costs: float, variable_costs: float) -> dict:
    """Calculate net profit and profit margin percentage."""
    total_costs = cost_of_goods + fixed_costs + variable_costs
    profit = revenue - total_costs
    return {"profit": round(profit, 2), "profit_margin_percent": round((profit / revenue * 100) if revenue > 0 else 0, 2)}

def calculate_roi(initial_investment: float, final_value: float) -> dict:
    """Calculate Return on Investment (ROI) percentage."""
    if initial_investment == 0:
        return {"error": "Investment cannot be zero"}
    return {"roi_percent": round(((final_value - initial_investment) / initial_investment) * 100, 2)}

def calculate_loan_eligibility(annual_income: float, debt_to_income_ratio: float = 0.4) -> dict:
    """Estimate maximum eligible loan based on annual income and debt-to-income ratio."""
    return {"max_loan_eligible": round(annual_income * debt_to_income_ratio, 2)}

def calculate_project_cost(material_cost: float, labor_cost: float, equipment_cost: float, contingency_percent: float = 10) -> dict:
    """Calculate total project setup cost including contingency percentage."""
    subtotal = material_cost + labor_cost + equipment_cost
    return {"total_project_cost": round(subtotal + subtotal * (contingency_percent / 100), 2)}

def calculate_monthly_cash_flow(monthly_revenue: float, monthly_expenses: float) -> dict:
    """Calculate net monthly cash flow (revenue minus expenses)."""
    return {"monthly_cash_flow": round(monthly_revenue - monthly_expenses, 2)}

def calculate_simple_interest(principal: float, annual_rate: float, years: int) -> dict:
    """Calculate simple interest and total amount over years."""
    interest = principal * (annual_rate / 100) * years
    return {"interest": round(interest, 2), "total_amount": round(principal + interest, 2)}

def calculate_compound_interest(principal: float, annual_rate: float, years: int, compounding_frequency: int = 12) -> dict:
    """Calculate compound interest and total amount."""
    if compounding_frequency <= 0:
        return {"error": "compounding_frequency must be > 0"}
    rate = annual_rate / 100
    total_amount = principal * ((1 + rate / compounding_frequency) ** (compounding_frequency * years))
    return {"interest": round(total_amount - principal, 2), "total_amount": round(total_amount, 2)}

TOOL_FUNCTIONS = {
    "calculate_emi": calculate_emi,
    "calculate_break_even": calculate_break_even,
    "calculate_profit": calculate_profit,
    "calculate_roi": calculate_roi,
    "calculate_loan_eligibility": calculate_loan_eligibility,
    "calculate_project_cost": calculate_project_cost,
    "calculate_monthly_cash_flow": calculate_monthly_cash_flow,
    "calculate_simple_interest": calculate_simple_interest,
    "calculate_compound_interest": calculate_compound_interest,
}

FINANCE_TOOLS = list(TOOL_FUNCTIONS.values())

def execute_tool(tool_name: str, tool_input: dict) -> str:
    if tool_name not in TOOL_FUNCTIONS:
        return f"Unknown tool: {tool_name}"
    try:
        return str(TOOL_FUNCTIONS[tool_name](**tool_input))
    except Exception as e:
        return f"Error: {e}"

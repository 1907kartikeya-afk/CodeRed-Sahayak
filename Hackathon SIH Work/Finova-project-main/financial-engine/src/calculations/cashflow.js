/**
 * Cash Flow = Cash Inflow - Cash Outflow.
 * Note: this is distinct from Profit -- cash flow tracks actual money
 * movement in the period, profit tracks revenue vs. expenses on paper.
 * They can differ (e.g. unpaid invoices, deferred expenses).
 */
function calculateCashFlow(cashInflow, cashOutflow) {
  if (typeof cashInflow !== "number" || typeof cashOutflow !== "number") {
    throw new Error("Cash inflow and outflow must be numbers.");
  }
  return cashInflow - cashOutflow;
}

module.exports = calculateCashFlow;

/**
 * Profit = Revenue - Total Expenses.
 * Standard accounting formula, no assumptions involved.
 */
function calculateProfit(revenue, totalExpenses) {
  if (typeof revenue !== "number" || typeof totalExpenses !== "number") {
    throw new Error("Revenue and totalExpenses must be numbers.");
  }
  return revenue - totalExpenses;
}

module.exports = calculateProfit;

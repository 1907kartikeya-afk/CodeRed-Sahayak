/**
 * Profit Margin = (Profit / Revenue) * 100
 * Standard accounting formula.
 */
function calculateProfitMargin(profit, revenue) {
  if (typeof profit !== "number" || typeof revenue !== "number") {
    throw new Error("Profit and revenue must be numbers.");
  }
  if (revenue === 0) return 0;
  return (profit / revenue) * 100;
}

module.exports = calculateProfitMargin;

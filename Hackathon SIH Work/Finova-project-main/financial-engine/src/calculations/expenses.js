/**
 * Total Expenses = sum of every value in the expenses object
 * (rent, labor, materials, utilities, etc. -- whatever categories
 * are passed in).
 */
function calculateTotalExpenses(expenses) {
  if (!expenses || typeof expenses !== "object") {
    throw new Error("Expenses must be an object of category: amount pairs.");
  }
  return Object.values(expenses).reduce((sum, amount) => {
    if (typeof amount !== "number" || !Number.isFinite(amount)) {
      throw new Error("Every expense amount must be a valid number.");
    }
    return sum + amount;
  }, 0);
}

module.exports = calculateTotalExpenses;

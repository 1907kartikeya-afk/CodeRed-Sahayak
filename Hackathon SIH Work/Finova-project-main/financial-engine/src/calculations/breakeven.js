/**
 * Break-even units = Fixed Costs / (Selling Price - Variable Cost)
 * "Selling Price - Variable Cost" is the contribution margin per unit --
 * how much each unit sold actually contributes toward covering fixed costs.
 */
function calculateBreakEvenUnits(fixedCosts, sellingPrice, variableCost) {
  if (
    typeof fixedCosts !== "number" ||
    typeof sellingPrice !== "number" ||
    typeof variableCost !== "number"
  ) {
    throw new Error("Fixed costs, selling price, and variable cost must be numbers.");
  }

  const contributionMargin = sellingPrice - variableCost;

  if (contributionMargin <= 0) {
    throw new Error(
      "Selling price must be greater than variable cost -- otherwise the business can never break even (it loses money on every unit sold)."
    );
  }

  return Math.ceil(fixedCosts / contributionMargin);
}

module.exports = calculateBreakEvenUnits;

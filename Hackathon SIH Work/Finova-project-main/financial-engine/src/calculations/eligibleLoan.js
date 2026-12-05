/**
 * Eligible Loan = the smaller of (the loan amount actually needed) and
 * (the scheme's maximum allowed loan). Standard capping logic -- a
 * scheme will never lend more than its own ceiling, no matter how big
 * the project is.
 */
function calculateEligibleLoan(calculatedLoan, maximumLoan) {
  if (typeof calculatedLoan !== "number" || typeof maximumLoan !== "number") {
    throw new Error("Calculated loan and maximum loan must be numbers.");
  }
  return Math.max(0, Math.min(calculatedLoan, maximumLoan));
}

module.exports = calculateEligibleLoan;

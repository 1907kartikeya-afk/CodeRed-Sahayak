/**
 * ROI (%) = (Profit / Investment) * 100
 *
 * NOTE: this treats `profit` as the return for the same period the
 * investment figure represents. If `profit` in your data is a MONTHLY
 * figure and `investment` is a one-time total, this gives you monthly
 * ROI, not annual. For an annualized figure, multiply profit by 12
 * before calling this (or multiply the result by 12) -- decide based
 * on how you're presenting it to the user, and be consistent.
 */
function calculateROI(profit, investment) {
  if (typeof profit !== "number" || typeof investment !== "number") {
    throw new Error("Profit and investment must be numbers.");
  }
  if (investment === 0) return 0;
  return (profit / investment) * 100;
}

module.exports = calculateROI;

/**
 * Loan Amount = Project Cost - Margin Capital.
 *
 * This function only receives `feasibleProjectCost` (not marginCapital
 * directly), so it re-derives the margin portion using the SAME
 * MARGIN_RATE constant from projectCost.js -- since projectCost was
 * built as (marginCapital / MARGIN_RATE), algebraically:
 *   marginCapital = projectCost * MARGIN_RATE
 *   loanAmount    = projectCost - marginCapital
 *                 = projectCost * (1 - MARGIN_RATE)
 *
 * ⚠️ Same placeholder-percentage caveat as projectCost.js applies here --
 * if you update MARGIN_RATE there, this file picks it up automatically
 * since it imports the same constant. Don't hardcode a second copy.
 */

const { MARGIN_RATE } = require("./projectCost");

function calculateLoanAmount(feasibleProjectCost) {
  if (typeof feasibleProjectCost !== "number" || feasibleProjectCost <= 0) {
    throw new Error("Project cost must be a positive number.");
  }
  return feasibleProjectCost * (1 - MARGIN_RATE);
}

module.exports = calculateLoanAmount;

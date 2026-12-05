/**
 * ⚠️ PLACEHOLDER ASSUMPTION -- VERIFY BEFORE TREATING AS FACT ⚠️
 *
 * Government subsidy schemes (like PMEGP) require the entrepreneur to
 * contribute a "margin money" percentage of the total project cost
 * themselves, with the rest coming from a bank loan (plus subsidy).
 * That percentage varies by category (general / SC-ST / women / etc.)
 * and by scheme -- it is commonly 10% for general category, but this
 * is NOT guaranteed to be the current, correct figure for every scheme.
 *
 * This file assumes a flat 10% margin requirement to back-calculate
 * total project cost from the user's available margin capital:
 *   projectCost = marginCapital / MARGIN_RATE
 *
 * TODO before demo/production: confirm the real margin percentage
 * against the actual scheme(s) you're citing, ideally per-category,
 * and update MARGIN_RATE (or make it a parameter) accordingly.
 */

const MARGIN_RATE = 0.10; // 10% -- see warning above

function calculateProjectCost(marginCapital) {
  if (typeof marginCapital !== "number" || marginCapital <= 0) {
    throw new Error("Margin capital must be a positive number.");
  }
  return marginCapital / MARGIN_RATE;
}

module.exports = calculateProjectCost;
module.exports.MARGIN_RATE = MARGIN_RATE;

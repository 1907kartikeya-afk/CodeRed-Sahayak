/**
 * ⚠️ PLACEHOLDER SCHEME DATA -- VERIFY BEFORE TREATING AS FACT ⚠️
 *
 * Selects a representative government loan scheme based on project
 * cost tier. The scheme names are real (Mudra Shishu/Kishor/Tarun,
 * PMEGP, Stand-Up India), but the exact interest rates, loan caps,
 * and tenure shown here are ILLUSTRATIVE, not pulled from a verified
 * current official source. Actual rates vary by bank, change over
 * time, and depend on category/sector.
 *
 * TODO before demo/production: replace these with numbers verified
 * against the same scheme documents you're already feeding into your
 * RAG chatbot backend -- ideally, generate this table FROM that same
 * verified data instead of hardcoding it separately, so the calculator
 * and the chatbot can never contradict each other.
 */

const SCHEME_TIERS = [
  {
    maxProjectCost: 50000,
    scheme: "Mudra - Shishu",
    maximumLoan: 50000,
    interestRate: 9.0,
    tenureYears: 5,
    moratoriumMonths: 0,
  },
  {
    maxProjectCost: 500000,
    scheme: "Mudra - Kishor",
    maximumLoan: 500000,
    interestRate: 9.5,
    tenureYears: 5,
    moratoriumMonths: 0,
  },
  {
    maxProjectCost: 1000000,
    scheme: "Mudra - Tarun",
    maximumLoan: 1000000,
    interestRate: 10.0,
    tenureYears: 5,
    moratoriumMonths: 0,
  },
  {
    maxProjectCost: 2500000,
    scheme: "PMEGP",
    maximumLoan: 2500000,
    interestRate: 8.0,
    tenureYears: 7,
    moratoriumMonths: 6,
  },
  {
    maxProjectCost: 10000000,
    scheme: "Stand-Up India",
    maximumLoan: 10000000,
    interestRate: 9.0,
    tenureYears: 7,
    moratoriumMonths: 6,
  },
];

function selectScheme(projectCost) {
  if (typeof projectCost !== "number" || projectCost <= 0) {
    throw new Error("Project cost must be a positive number.");
  }

  const match = SCHEME_TIERS.find((tier) => projectCost <= tier.maxProjectCost);

  if (!match) {
    return {
      eligible: false,
      scheme: "None of the standard tiers match",
      reason: `Project cost of ${projectCost} exceeds the largest scheme tier covered here (${SCHEME_TIERS[SCHEME_TIERS.length - 1].maxProjectCost}). A custom bank/project loan would need manual review.`,
    };
  }

  return {
    eligible: true,
    scheme: match.scheme,
    maximumLoan: match.maximumLoan,
    interestRate: match.interestRate,
    tenureYears: match.tenureYears,
    moratoriumMonths: match.moratoriumMonths,
  };
}

module.exports = selectScheme;

/**
 * Groups a monthly repayment schedule (from repaymentSchedule.js) into
 * 3-month quarters -- useful for showing a shorter summary view instead
 * of every single month.
 */
function generateQuarterlyRepayment(monthlySchedule) {
  if (!Array.isArray(monthlySchedule)) {
    throw new Error("monthlySchedule must be an array.");
  }

  const quarters = [];

  for (let i = 0; i < monthlySchedule.length; i += 3) {
    const quarterMonths = monthlySchedule.slice(i, i + 3);
    const totalPayment = quarterMonths.reduce((sum, m) => sum + m.payment, 0);
    const totalPrincipal = quarterMonths.reduce((sum, m) => sum + m.principalPaid, 0);
    const totalInterest = quarterMonths.reduce((sum, m) => sum + m.interestPaid, 0);
    const endingBalance = quarterMonths[quarterMonths.length - 1].outstandingBalance;

    quarters.push({
      quarter: Math.floor(i / 3) + 1,
      months: quarterMonths.map((m) => m.month),
      totalPayment: Math.round(totalPayment * 100) / 100,
      totalPrincipal: Math.round(totalPrincipal * 100) / 100,
      totalInterest: Math.round(totalInterest * 100) / 100,
      endingBalance,
    });
  }

  return quarters;
}

module.exports = generateQuarterlyRepayment;

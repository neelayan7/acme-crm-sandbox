// Who can see which deals. ENGINEER ZONE.
// Today: everyone in the company sees every deal.
export function visibleDeals(user, deals) {
  return deals.filter((deal) => deal.companyId === user.companyId);
}

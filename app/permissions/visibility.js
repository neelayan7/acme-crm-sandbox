// Who can see which deals. ENGINEER ZONE.
// New: if the company turned on "team only", reps see their own team's deals.
export function visibleDeals(user, deals, settings = {}) {
  const sameCompany = deals.filter((deal) => deal.companyId === user.companyId);
  if (!settings.teamOnly || user.role === "admin") return sameCompany;
  return sameCompany.filter((deal) => user.teams.includes(deal.team));
}

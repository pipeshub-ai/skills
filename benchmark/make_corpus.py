"""Builds a fictional company's documents (Quillfeather Logistics) for the benchmark. Deterministic."""
import random, pathlib, textwrap
import os; out = pathlib.Path(os.environ.get("OUT", pathlib.Path(__file__).parent / "corpus")); out.mkdir(exist_ok=True)
MANIFEST = out / ".generated"  # names written by the last run; only these are removed before regenerating
for name in (MANIFEST.read_text().split() if MANIFEST.exists() else []):
    (out / name).unlink(missing_ok=True)
written = []
def w(name, body):
    (out / name).write_text(textwrap.dedent(body).strip() + "\n"); written.append(name)

w("travel-and-expense-policy-v3.md", """
# Travel and Expense Policy (Version 3)
Effective 1 January 2025. Owner: Finance.
## Allowances
- Meal per diem, domestic (United States): USD 60 per day.
- Meal per diem, international: USD 90 per day.
- Hotel cap, London: GBP 180 per night. Hotel cap, other cities: USD 220 per night.
## Approvals
Any single expense above USD 5,000 must be approved by the CFO before booking.
## Submitting expenses
Submit receipts in Ledgerly within 45 days of the expense.
""")
w("travel-and-expense-policy-v4.md", """
# Travel and Expense Policy (Version 4)
Effective 1 March 2026. Owner: Finance. This version replaces Version 3 in full.
## Allowances
- Meal per diem, domestic (United States): USD 75 per day.
- Meal per diem, international: USD 95 per day.
- Hotel cap, London: GBP 220 per night. Hotel cap, other cities: USD 240 per night.
## Approvals
Any single expense above USD 5,000 must be approved by the VP Finance (currently Marisol Reyes) before booking.
## Submitting expenses
Submit receipts in Ledgerly within 30 days of the expense. Late claims need a manager's note.
""")
w("finance-sync-notes-2026-05.md", """
# Finance sync, 14 May 2026
Attendees: Marisol Reyes, Ines Carvalho, Owen Pike.
- Owen proposed raising the domestic meal per diem to USD 85 for 2027. No decision; revisit in Q4.
- Ledgerly rollout to the Pune office is complete.
- Action: Ines to share the deal desk backlog.
""")
w("office-directory.md", """
# Office directory
| Office | Region | Address note | Office lead |
| --- | --- | --- | --- |
| Austin (headquarters) | United States | Congress Ave | Owen Pike |
| Rotterdam | European Union (Netherlands) | Wilhelminakade | Saskia de Vries |
| Pune | India | Baner | Arjun Mehta |
| Toronto | Canada | King St W | Chloe Tremblay |
Employees follow the policies of the region their office is in.
""")
w("parental-leave-policy.md", """
# Parental leave policy
Effective 1 January 2026. Owner: People team.
Paid leave for the primary caregiver depends on the employee's region:
- United States: 16 weeks fully paid.
- European Union offices: 20 weeks fully paid.
- India: 26 weeks fully paid, in line with the Maternity Benefit Act.
- Canada: 12 weeks of top-up to full salary on top of government benefits.
Secondary caregivers in every region receive 6 weeks fully paid.
""")
w("it-remote-access.md", """
# Remote access standard
All remote access to internal systems goes through the company VPN, which runs WireGuard through the Tern client.
Install Tern from the Self Service app; do not use any other VPN client. Production access additionally needs a hardware security key.
""")
w("laptop-refresh-standard.md", """
# Laptop refresh standard
Engineering roles receive a new laptop every 36 months. All other roles are refreshed every 48 months.
Request a refresh through the Gatekeeper portal two weeks before your refresh date.
""")
w("incident-INC-2291-postmortem.md", """
# Postmortem: INC-2291
Date: 14 October 2026. Duration: 47 minutes. Severity: SEV-2.
## Impact
Dispatchers could not create new routes; the route-planner service returned errors for all route requests.
## Root cause
The TLS certificate on the internal geocoder endpoint expired. Route-planner depends on the geocoder and failed closed.
## Follow-ups
Automate certificate renewal for internal endpoints (owner: Maps Infra).
""")
w("service-catalog.md", """
# Service catalog
| Service | Owning team | Tier |
| --- | --- | --- |
| route-planner | Fleet Optimization | Tier 1 |
| billing-svc | Payments Platform | Tier 1 |
| geocoder | Maps Infra | Tier 1 |
| dock-scheduler | Yard Experience | Tier 2 |
| notifications | Platform Core | Tier 2 |
""")
w("team-directory-2026.md", """
# Team directory (current, updated September 2026)
| Team | Engineering manager | Escalation manager |
| --- | --- | --- |
| Fleet Optimization | Dana Okafor | Dana Okafor |
| Payments Platform | Tomasz Wierzbicki | Ines Carvalho |
| Maps Infra | Lena Fischer | Lena Fischer |
| Yard Experience | Kofi Mensah | Kofi Mensah |
| Platform Core | Hannah Lindqvist | Owen Pike |
""")
w("team-directory-2025.md", """
# Team directory (2025)
| Team | Engineering manager | Escalation manager |
| --- | --- | --- |
| Fleet Optimization | Rafael Duarte | Rafael Duarte |
| Payments Platform | Tomasz Wierzbicki | Marisol Reyes |
| Maps Infra | Lena Fischer | Lena Fischer |
""")
w("account-harbor-logistics.md", """
# Account: Harbor Logistics
Plan: Enterprise. Renewal signed 2 September 2026 for three years.
Pricing exception: approved through deal desk request DD-0412. Champion: VP Operations.
""")
w("deal-desk-log-2026.md", """
# Deal desk log, 2026
| Request | Customer | Discount | Approved by | Date |
| --- | --- | --- | --- | --- |
| DD-0398 | Coastal Freightways | 10% | Owen Pike | 2026-07-21 |
| DD-0412 | Harbor Logistics | 18% | Ines Carvalho | 2026-08-28 |
| DD-0419 | Bluewater Shipping | 12% | Ines Carvalho | 2026-09-30 |
""")
w("account-bluewater-shipping.md", """
# Account: Bluewater Shipping
Plan: Enterprise Plus. 240 seats. Renewal due June 2027.
""")
w("pricing-and-sla.md", """
# Plans and service levels
| Plan | Monthly uptime commitment | Support |
| --- | --- | --- |
| Standard | 99.5% | Business hours |
| Enterprise | 99.9% | 24x5 |
| Enterprise Plus | 99.95% | 24x7 with a named engineer |
""")
w("pricing-proposal-2027-draft.md", """
# DRAFT: 2027 packaging proposal (not approved)
Idea: raise the Enterprise Plus uptime commitment to 99.99% and add a Premier tier. Under discussion; nothing here is in effect.
""")
w("data-retention-schedule.md", """
# Data retention schedule
| Data | Retention | Basis |
| --- | --- | --- |
| Driver GPS logs | 13 months | GDPR Article 5(1)(e), storage limitation |
| Delivery photos | 24 months | Contract terms |
| Support tickets | 5 years | Legitimate interest |
""")
w("product-roadmap-h2-2026.md", """
# Product roadmap, second half of 2026 (published July 2026)
- Dock Scheduler general availability: 15 October 2026.
- Route-planner multi-stop optimisation: December 2026.
""")
w("launch-memo-dock-scheduler.md", """
# Launch memo: Dock Scheduler
Updated 6 October 2026. General availability moves from 15 October to 19 November 2026.
Reason: the carrier EDI certification with two launch customers took longer than planned. Beta customers are unaffected.
""")
w("board-update-q2-2026.md", """
# Board update, Q2 2026
Revenue for Q2 2026 was USD 14.2 million, up 31% year on year. Gross margin 71%.
""")

w("northwind-travel-policy.md", """
# Northwind Trading travel policy

Northwind Trading is a fictional company used for testing.

## Booking

Book all flights and hotels through the company travel portal at least 14 days before departure. Bookings made later need written approval from your manager.

## Flights

Economy class is the default for all flights. Premium economy is allowed on flights longer than 6 hours. Business class needs approval from a vice president.

## Hotels

The nightly hotel limit is 180 US dollars in most cities and 260 US dollars in New York, London, Tokyo and Zurich.

## Meals

The daily meal allowance while travelling is 75 US dollars. Keep itemised receipts for every meal over 25 US dollars.

## Expense claims

Submit expense claims within 30 days of returning. Claims submitted after 60 days are not reimbursed.
""")  # a different company's policy: a distractor

random.seed(7)
teams = ["Fleet Optimization", "Payments Platform", "Maps Infra", "Yard Experience", "Platform Core", "Finance", "People", "Sales", "Support"]
people = ["Avery Chen", "Noor Haddad", "Mateo Silva", "Grace Obi", "Jonas Berg", "Mei Tanaka", "Ravi Iyer", "Elena Popescu", "Sam Ortiz", "Yara Nassar"]
topics = ["travel booking", "expense reports", "on-call rotation", "incident review", "customer renewal", "discount request", "data retention", "launch planning", "uptime reporting", "laptop requests", "VPN issues", "parental leave questions", "hotel bookings", "per diem questions", "SLA credits", "deal desk queue", "certificate renewals", "service ownership", "roadmap changes", "board prep"]
customers = ["Coastal Freightways", "Northgate Haulage", "Pinecrest Cargo", "Redline Couriers", "Summit Carriers", "Ironbridge Transport", "Lakeshore Movers", "Granite Express"]
sentences = [
 "{p} raised a question about {t} and agreed to follow up with {q} by Friday.",
 "The {team} team reviewed {t}; no policy change was made and the current documents still apply.",
 "{c} asked about {t}; the account team will answer from the published plan documents.",
 "We discussed {t} at length. {p} will draft a short note for the wiki.",
 "Open question on {t}: {q} thinks the process is too slow and wants a simpler form.",
 "Metrics for {t} look stable week over week. No action needed.",
 "{p} shared feedback from {c} about {t}; tracked in the backlog.",
 "Reminder: questions about {t} go to the {team} channel, not direct messages.",
]
for i in range(1, int(os.environ.get("N", "100")) + 1):
    kind = random.choice(["weekly-update", "meeting-notes", "customer-call", "rfc", "retro"])
    team = random.choice(teams); title = f"{kind.replace('-', ' ').title()}: {team} #{i}"
    paras = []
    for _ in range(random.randint(10, 18)):
        s = random.choice(sentences).format(p=random.choice(people), q=random.choice(people), t=random.choice(topics), team=random.choice(teams), c=random.choice(customers))
        paras.append(s)
    body = "\n\n".join(" ".join(paras[j:j+3]) for j in range(0, len(paras), 3))
    w(f"{kind}-{i:03d}.md", f"# {title}\nDate: 2026-{random.randint(1,11):02d}-{random.randint(1,28):02d}\n\n{body}")
MANIFEST.write_text("\n".join(written) + "\n")
print(len(written), "documents,", sum(len((out / n).read_text().split()) for n in written), "words")

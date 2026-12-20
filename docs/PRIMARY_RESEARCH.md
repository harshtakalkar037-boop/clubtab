# Primary research pack & evidence register

**Status: research instrument ready; no campus primary responses/interviews were conducted in this workspace.** Actual sample = **0**. No quotations, survey percentages, restaurant commitments or usability outcomes are claimed. This is a material submission gap: the official competition page says each entry must include at least one form of campus-level validation.

## Why no result is claimed
No applicable supplied competition research, campus contact list, participant consent, venue access or survey responses were available in the workspace. We did not fabricate a 40-person survey, eight organisers, two faculty, two restaurants, or a concierge experiment. This pack is ready for collection, not a substitute for collection.

## Survey instrument (organisers, 5–7 minutes)
Intro/consent: “We are evaluating a student project about event food planning. Participation is voluntary. Do not provide attendee names, phone numbers, or sensitive information. We will report aggregate responses only. You may stop at any time.”

1. How many college events with food have you helped organise in the past 12 months? (0 / 1 / 2–3 / 4–6 / 7+)
2. Typical attendance band? (<20 / 20–39 / 40–79 / 80–149 / 150+)
3. How is food usually arranged? (Swiggy / other delivery app / direct restaurant / caterer / canteen / mixed / other)
4. Walk through your last event’s process. (Open text)
5. How many people-hours did organiser(s) spend on menu, counts, approvals, payments and follow-up? (Numeric estimate; specify whether total team hours)
6. How did you estimate quantities? (registration counts / RSVP / historical / fixed guess / caterer recommendation / other)
7. Were veg, non-veg, Jain/other requirements recorded? (all / some / no / not applicable); did the delivered mix match? (yes / partly / no / unknown)
8. Were allergies recorded and separately confirmed with the food provider? (yes / no / not applicable / prefer not to say)
9. What went wrong? (budget overshoot / missing meals / dietary mismatch / delay / invoice / payment reconciliation / other / none)
10. How was budget approval obtained? How easy was the invoice/reimbursement? (open text)
11. Rank the top two improvements: consolidated RSVP+diets / budget guardrail / pre-approved bundles / coordinator approval / reliable arrival estimate / invoice+report / repeat templates / other.
12. Would you try a tool that assembles a proposed event plan and sends it for approval? (definitely / probably / unsure / probably not / definitely not); why?
13. What would prevent adoption? (existing process works / delivery reliability / privacy / dietary safety / restaurant capacity / approvals / fees / account policy / other)
14. If invited to test a prototype, may we contact you? (separate optional consent field; store contact information separately from responses.)

## Interview prompts (separate versions)
**Student organiser (target 8, convenience sample; do not imply representative):** latest event timeline; who made each decision; actual count vs expected; cost per person and budget cap; menu quote process; order minimums/lead times; dietary exception handling; invoice format; failure and workaround; what must be better to switch; test a 3-minute prototype.

**Faculty/treasurer (target 2):** authorisation threshold and evidence; allowed payers; invoice and expense documentation; control/audit needs; rejected/revised spend process; privacy expectations; vendor onboarding; conditions for adoption.

**Nearby restaurant (target 2):** capacity by time/window; minimum notice; reliable quantities; menu/package feasibility; Jain/allergen handling and cross-contact limitations; cancellations; payment terms; delivery hand-off constraints; willingness to accept structured event request; what proof before committing.

## Concierge test protocol
Recruit 3–5 upcoming events only after consent. For one event, time the existing process (organiser-reported, with start/end definitions). Independently time task steps in a ClubTab prototype session. Track: setup minutes; number of messages/calls; unresolved preference count; budget accuracy; approval iterations; order completion; actual/predicted arrival; invoice retrieval time. Do not place orders or share attendee files without organiser permission. Compare medians only with n and ranges visible. Record negative cases. This has not been run.

## Evidence ledger (as of 20 Dec 2026)
| Claim | Status | What supports it / limitation |
|---|---|---|
| Competition requires a campus validation form and up to five business-case slides; business case 70%, prototype 30% | Verified official brief | Official competition site, [S1]. Mandatory validation still missing here. |
| Swiggy Food has a Group Ordering feature for shared carts | Reported feature | Moneycontrol reports launch details (up to 40 people, early AOV claim); treat 3.7× as launch-period, company-reported result, not a current causal benchmark [S4]. |
| Swiggy operated an XL EV fleet in a Gurugram pilot/launch | Verified company press release | 20 EVs delivered 3,500 meals to officials at 580+ polling booths in an event deployment. This demonstrates a large-order occasion/operation, not general-campus availability [S5]. |
| Swiggy Food MCP has discovery/menu/cart/checkout/tracking capabilities | Verified documentation | Food server docs say 20 tools, endpoint `https://mcp.swiggy.com/food`; OAuth 2.1+PKCE; tool access is account/whitelist dependent [S2, S3]. |
| Live Food MCP access is enabled for this prototype | Not verified / not true in this deliverable | No Swiggy allowlisting, account consent, OAuth, or token supplied. No live MCP call made. |
| College clubs have this pain frequently, average event is 60 people, or will adopt this workflow | Hypothesis | Must be measured in campus interviews/survey. Sample number 60 in demo is a design scenario, not research. |
| ClubTab will create incremental GOV/revenue or positive unit economics | Hypothesis / illustrative model | No Swiggy internal data, restaurant terms, pilot, or campus responses. Sensitivity model is in `UNIT_ECONOMICS.xlsx`. |
| Jain meals and allergy safety can be assured by CSV tags | Not supported | A preference tag is not a food-safety guarantee. Restaurant confirmation and cross-contact controls are needed; MVP does not certify safety. |

## Reporting template (do not fill with invented figures)
- Collection window: __________
- College(s), club(s): __________
- Organiser survey n (completed / started): ___ / ___
- Interviews: organisers ___; faculty ___; restaurants ___
- Recruitment method / non-response limitations: __________
- Median event size (and range, n): __________
- Median total organiser hours (and range, n): __________
- Dietary mismatch count (events with a reported incident / events asked): ___ / ___
- Invoice/reimbursement difficulty (verbatim coded themes; n): __________
- Willingness-to-test counts: __________
- Quotes (verbatim, permission confirmed, role-only attribution): __________
- Concierge events completed and protocol deviations: __________
- What changed in the product after evidence: __________

## Ethics & privacy
Use voluntary participation; no false Swiggy affiliation; collect the minimum; separate contact data from responses; delete raw files when coding is complete; obtain explicit permission for quotes/screenshots; do not upload real registrations to this demo. For an actual pilot, define lawful basis, retention, access control, deletion, security, and allergy-risk disclaimer with Swiggy and campus counsel.

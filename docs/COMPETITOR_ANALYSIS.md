# Competitive and substitute analysis

**Scope:** product comparison based on public documentation/reporting available 20 Dec 2026. Feature-level availability can vary by geography, account and app version. This is not an exhaustive vendor diligence.

| Alternative | What it is good at | Gaps vs ClubTab’s proposed job | ClubTab implication |
|---|---|---|---|
| Swiggy Group Ordering | Shared cart, multiple people add items to one restaurant cart; press reports launch supported up to 40 participants | Not a full event procurement workflow: registration file/diet segmentation, approved amount, faculty decision trail, event-specific record, post-event report are not the shared-cart job | ClubTab should not rebuild cart collaboration. If Swiggy Group Order already suits a low-friction event, ClubTab should hand off/avoid duplicate flows. |
| Zomato group ordering | Similar shared-cart alternative reported around same 2024 window | Same category of cart collaboration; public sources reviewed do not establish event approval/reporting workflow | Feature parity is not differentiation. ClubTab’s hypothesis is pre-order governance and close-out. |
| Local caterer | Can quote bulk packages, offer fixed quantities, staffing/serving and custom arrangements | Quote/communication and invoice workflow may be manual; availability, minimums and lead time vary; often stronger than app delivery for larger or served events | ClubTab should route >volume, setup or service needs to caterers rather than force a marketplace order. Pilot compare full delivered cost and reliability, not app basket price alone. |
| Campus canteen / institutional vendor | Near venue, local familiarity, campus access and potentially lower logistics friction | May have limited variety, availability, digital approvals, pre-booking or event reporting; varies campus-to-campus | A campus-specific vendor should be eligible as a supply option if they can provide dependable item/price/capacity data. |
| Event management / RSVP tools | Registrations, invitations, schedules, attendance and communication | Food procurement may not be the product’s core workflow; integrations may not expose dietary data | Integrate/import only minimum fields; do not recreate event registration. CSV is an MVP bridge, not a strategic moat. |
| Corporate catering / institutional procurement software | Procurement approvals, vendor controls, invoice and reporting may be robust | Often designed for enterprise admins, contracted caterers and office workflows; may be heavy for student club event size | Validate actual campus incumbent tools before positioning. Institutions could already solve the problem with procurement suites. |
| Food ordering apps / bulk order desk | Menu discovery, checkout, delivery network, restaurant supply | Bulk capacity and split diets are not guaranteed by consumer checkout; operational response may vary | ClubTab needs restaurant acceptance/capacity confirmation, failover, cut-off times and explicit limits; cannot promise marketplace fulfilment by UI alone. |

## The answer to “why not just Group Order?”
Group Order distributes cart input; ClubTab proposes an organiser-owned event record and control plane **before and after** the cart: one roster-derived count, unresolved preference handling, budget ceiling, authorised approval, restaurant capacity check, event-specific handoff, invoice/expense record and repeat template. The organiser is accountable for the event; students are attendees. A shared cart may be a downstream mechanism, not the product. Avoid overselling: current Group Ordering may be enough for simpler groups, and 40 is below the requested 60-person demo. ClubTab must prove less organiser effort / fewer exceptions and increased incremental orders vs manual caterer/canteen and existing group order.

## Differentiation hypothesis test
At least 8 organisers should compare the current process and a timed prototype. Primary success criteria: ≥30% reduction in organiser-reported coordination minutes (pilot threshold, not result), no worse dietary exception rate, within-budget rate, on-time event arrival, and incremental order share vs alternative. If governance features do not move these outcomes or use frequency is too low, do not build a standalone product; embed a light event-order mode inside existing Swiggy surfaces.

## Source notes
- Official Food for Thought brief [S1]
- Official Swiggy Group Ordering launch details were reported by Moneycontrol [S4].
- Swiggy XL official press release [S5].
- No product-by-product institutional vendor comparison or campus incumbent research was supplied; comparisons beyond publicly verifiable features are hypotheses, not audited claims.

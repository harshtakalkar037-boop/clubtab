from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from pptx import Presentation
from pptx.util import Inches as PI, Pt as PPT
from pptx.dml.color import RGBColor as PRGB
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.utils import get_column_letter
import os
ROOT=Path(__file__).resolve().parents[1]
DOCS=ROOT/'docs'; PRES=ROOT/'presentation'; ASSET=ROOT/'assets'
ORANGE='FC8019'; DARK='242620'; MID='66675F'; PALE='FFF5EA'; LINE='E8E8E1'; GREEN='2E8055'

def shade(cell,fill):
    tcPr=cell._tc.get_or_add_tcPr(); shd=OxmlElement('w:shd');shd.set(qn('w:fill'),fill);tcPr.append(shd)
def set_cell_text(cell,text,bold=False,color=DARK,size=9):
    cell.text=''; p=cell.paragraphs[0];p.paragraph_format.space_after=Pt(2);r=p.add_run(str(text));r.bold=bold;r.font.name='Aptos';r.font.size=Pt(size);r.font.color.rgb=RGBColor.from_string(color);cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER

def build_docx():
    d=Document(); sec=d.sections[0];sec.top_margin=Inches(.68);sec.bottom_margin=Inches(.65);sec.left_margin=Inches(.78);sec.right_margin=Inches(.78)
    styles=d.styles; styles['Normal'].font.name='Aptos';styles['Normal'].font.size=Pt(9.5);styles['Normal'].font.color.rgb=RGBColor.from_string(DARK);styles['Normal'].paragraph_format.space_after=Pt(5)
    for st,size,col in [('Title',30,ORANGE),('Heading 1',17,DARK),('Heading 2',12,ORANGE),('Heading 3',10,DARK)]:
        styles[st].font.name='Aptos Display';styles[st].font.size=Pt(size);styles[st].font.bold=True;styles[st].font.color.rgb=RGBColor.from_string(col)
    header=sec.header.paragraphs[0];header.text='CLUBTAB  /  FOOD FOR THOUGHT 2.0  /  CONCEPT PROPOSAL';header.style='Caption';header.runs[0].font.color.rgb=RGBColor.from_string('88887F');header.runs[0].font.size=Pt(7)
    footer=sec.footer.paragraphs[0];footer.alignment=WD_ALIGN_PARAGRAPH.RIGHT
    rr=footer.add_run('Independent competition concept · confidential submission material  |  ');rr.font.size=Pt(7);rr.font.color.rgb=RGBColor.from_string('88887F')
    field=OxmlElement('w:fldSimple');field.set(qn('w:instr'),'PAGE');footer._p.append(field)
    p=d.add_paragraph();p.paragraph_format.space_before=Pt(66);r=p.add_run('CLUBTAB');r.bold=True;r.font.size=Pt(38);r.font.color.rgb=RGBColor.from_string(ORANGE)
    p=d.add_paragraph();p.paragraph_format.space_after=Pt(8);r=p.add_run('BY SWIGGY — BUSINESS CASE\nAND PRODUCT PROPOSAL');r.bold=True;r.font.name='Aptos Display';r.font.size=Pt(24);r.font.color.rgb=RGBColor.from_string(DARK)
    p=d.add_paragraph('A governed event-food workflow for college clubs and organisers');p.runs[0].italic=True;p.runs[0].font.size=Pt(14);p.runs[0].font.color.rgb=RGBColor.from_string(MID)
    d.add_paragraph('Prepared for Swiggy Food for Thought 2.0 · 20 December 2026')
    table=d.add_table(rows=1,cols=1);table.alignment=WD_TABLE_ALIGNMENT.CENTER;shade(table.cell(0,0),'FFF5EA');set_cell_text(table.cell(0,0),'EVIDENCE INTEGRITY NOTICE  |  This proposal contains a working prototype and verified public-source research. No campus primary responses were supplied or collected (n=0); no pilot results, restaurant commitments, live Swiggy MCP access, real orders, payments or outcome claims are asserted. Campus validation is an official brief requirement and remains a submission blocker.',True,'9A5519',10)
    d.add_paragraph('Competition status: official website lists registration closed 7 Dec 2026 and submission due 22 Dec 2026 (post-registration dates subject to confirmation). Teams must check the registered submission form. Keep repository/video private unless Swiggy approves publication. See final checklist.')
    d.add_page_break()
    def h(title,level=1): d.add_heading(title,level)
    def para(text): d.add_paragraph(text)
    def bullets(items):
        for x in items:d.add_paragraph(x,style='List Bullet')
    def table(headers,rows,widths=None):
        t=d.add_table(rows=1,cols=len(headers));t.alignment=WD_TABLE_ALIGNMENT.CENTER;t.style='Light Shading Accent 1'
        for i,x in enumerate(headers):shade(t.rows[0].cells[i],DARK);set_cell_text(t.rows[0].cells[i],x,True,'FFFFFF',8)
        for row in rows:
            c=t.add_row().cells
            for i,x in enumerate(row):set_cell_text(c[i],x,size=8)
        d.add_paragraph().paragraph_format.space_after=Pt(0)
        return t
    h('1. Executive summary')
    para('College clubs periodically procure meals for workshops, hackathons, seminars and festivals. The organiser’s job is larger than placing a group cart: estimate actual attendance, collect dietary preferences, stay within sanctioned funds, obtain approval, coordinate supply and provide accountable close-out. ClubTab proposes an event workspace that carries one approved requirement from roster to event expense record. It complements—not duplicates—Swiggy Group Ordering by focussing on event governance before cart creation and reporting afterwards.')
    para('The proposed Swiggy advantage is a repeatable, higher-intent food occasion and a structured way to help restaurants accept event-sized demand. Value is not yet proven: primary campus research is at n=0, economics are scenario assumptions, and live Swiggy access is not connected. Recommendation: a gated 8-week one-campus pilot, starting with demand interviews and manual restaurant fulfilment; only add production integration if incremental order share and contribution after servicing costs clear thresholds.')
    h('2. One-line concept')
    para('A verified account for college clubs and event organisers that turns “food for 60 at ₹150 each, by 4 PM” into a roster-informed, dietary-aware, budget-approved and trackable event-food plan with an expense record.')
    h('3. Problem statement')
    para('Student organisers face a fragmented procurement task across registrations, spreadsheets, messages, phone calls, menu quotes and reimbursement paperwork. Common failure modes to test—not claim as measured—include mismatched counts, unknown preferences, last-minute capacity changes, budget variance, delayed arrival and missing invoices. Existing group-order products address shared-cart input; they do not inherently own an event budget and approval record.')
    h('4. Target users and jobs')
    table(['User','Job to be done','Decision / risk'],[
        ('Club organiser / event lead','Convert event registrations into meal quantities and coordinate the handoff','Time, mistakes, accountability'),('Treasurer / faculty coordinator','Review purpose, limit and invoice trail before spend','Policy and budget control'),('Restaurant operator','Know quantity, split, lead time and capacity before accepting','Kitchen throughput, cancellations'),('Attendees','Receive an appropriate, clearly labelled meal','Preference accuracy and allergy safety'),('Swiggy operations / delivery','Fulfil an accepted, feasible order to the correct venue','Capacity, routing, service reliability')])
    h('5. Existing workflow and pain points')
    para('Illustrative current-state path: RSVP export → manual count → preference cleanup → WhatsApp menu search/quotes → spreadsheet budget → approval screenshot → app/caterer order → event-day calls → invoice chase → expense report. This is a workflow hypothesis, not an observed campus finding. A campus interview should capture actual steps, owner, elapsed person-hours, exception count and incumbent tools.')
    h('6. Evidence and primary research')
    para('Verified: the official competition brief requires campus-level validation (survey, interviews, observation, small experiment or concept test) and up to five slides; business case is weighted 70%, prototype 30% [S1]. Swiggy publicly described an XL EV deployment delivering 3,500 meals to election officials at 580+ booths in Gurugram; the company said 20 EVs were used. This is an event-scale logistics precedent, not proof of routine campus service [S5]. Press coverage of Swiggy’s 2024 group-order launch reported up to 40 participants and a launch-weekend AOV 3.7× its usual orders (reported as Swiggy’s early claim; not a causal or current benchmark) [S4].')
    para('Primary research conducted for this submission: none; actual n=0. The required survey and interview instrument is provided in `docs/PRIMARY_RESEARCH.md`; the report transparently specifies recruitment, consent, metrics and an optional concierge test. No quotes or response percentages are invented. This prevents the proposal from meeting the official validation requirement until the team collects and reports real campus evidence.')
    h('7. Verified facts vs hypotheses')
    table(['Category','What is known / proposed'],[
        ('Verified public facts','Official challenge requirements and timeline [S1]; MCP docs expose Food discovery/menu/cart/order/tracking tools and OAuth 2.1 + PKCE [S2,S3]; XL event-scale deployment [S5]; group-cart feature and reported launch results [S4].'),
        ('Research-backed observation','Shared carts reduce coordination for individual item selection; a high AOV claim is not proof of club-event repeat behaviour or incremental GOV.'),
        ('Hypotheses to validate','Organisers have recurring measurable coordination cost; approval/documentation feature changes choice; restaurants can meet the volume and diet mix; clubs repeat 1–2 times/month; incremental order share is material.'),
        ('Assumptions','60 attendee workshop, ₹150 cap/person, unit rates, commissions, event frequency, CAC and variable cost scenarios in workbook.'),
        ('Prototype demonstrations','Browser CSV parser, human correction, deterministic bundle arithmetic, simulated faculty decisions, invoice/report downloads, simulated tracking/handoff.'),
        ('Unavailable/not asserted','Live Swiggy MCP session, real menu, restaurant commitment, scheduled order, approval link, GST invoice, paid order, rider GPS or measured outcomes.')])
    h('8. Proposed solution and feature scope')
    bullets(['Verified club workspace (future authenticated institution flow; current demo label is synthetic).','Event setup: event, college/club, date, food arrival time, venue, headcount, per-person cap, requirements and special notes.','CSV intake of minimum fields; deterministic preference classification, error surfacing, human correction and missing-category stop.','Budget solver calculates quantities from attendee counts and compares simulated/live-verified menu candidates only when supported by actual data.','Fixed proposal snapshot and approval decision trail; material changes invalidate prior approval.','Order/cart handoff to Swiggy only after all party, capacity, address, price and payment requirements are met.','Event-specific delivery state, organiser handoff PIN, expense record, report and repeat template.','Restaurant event-readiness panel for requested quantity, split, lead time, capacity and acceptance (proposed; not an existing enrollment).'])
    h('9. User journey')
    para('Organizer creates event → imports roster → resolves unknown preferences → sees segment totals → sets cap → compares 1–3 feasible bundles → partner confirms capacity → coordinator approves immutable snapshot → user checks live Swiggy cart/address/payment → explicit order confirmation → status tracking → venue handoff → invoice/expense close-out → rebook. In the prototype, steps through approval and simulated tracking are interactive; every commerce operation is simulated or withheld.')
    h('10. Product screens and prototype')
    para('The app contains a demo landing/login route with a role selector, organiser dashboard, event wizard, CSV dietary analysis and editable row categories, budget planner, approval desk, payment/expense preview, event tracking/handoff, report/rebook, faculty preview and restaurant request panel. The role selector and login are demonstration-only; no identity verification, credential collection, production club verification, database persistence or external role access is implemented. Screenshots captured from the running app are in `assets/screenshots/`. The 60-person example is labelled demonstration data, not a customer or study.')
    h('11. Why not just Group Ordering?')
    para('Group Ordering is a useful multi-user shared cart. ClubTab’s proposed control point is the organiser’s event record: the count comes from registrations; unresolved dietary fields are visible; spending is constrained; a faculty decision attaches to a frozen proposal; a restaurant is asked about capacity; post-event spend is reportable; repeat configurations are reusable. One organiser—not 60 individual cart participants—owns the outcome. The evidence must show this overhead is large enough to merit a new workflow. For a casual group under the feature limit, Swiggy Group Order remains the simpler and better answer. The concept must integrate or deep-link rather than compete with it.')
    h('12. Swiggy MCP integration and truthful boundary')
    para('Official Swiggy Builders Club docs reviewed 20 Dec 2026 show Food at `POST https://mcp.swiggy.com/food`, 20 tools, and OAuth 2.1 + PKCE; production access is access-controlled/whitelist dependent [S2,S3]. Tool names are checked in the reference docs: `search_restaurants`, `search_menu`, `get_restaurant_menu`, `update_food_cart`, `get_food_cart`, `fetch_food_coupons`, `apply_food_coupon`, `get_payment_options`, `place_food_order`, `track_food_order`, and `get_food_delivery_status`. Full names, exact documented inputs and current exclusions are recorded in `docs/TECHNICAL_ARCHITECTURE.md`.')
    para('Current adapter is server-side and token-gated. It can request restaurant discovery (`search_restaurants` with `query`; current demonstration query “thali”), then shows the raw discovery response separately. The search does not prove event-location serviceability, capacity, prices or menu fit. Any alternative priced bundle stays clearly simulated. Menu/cart/order endpoints are not wired into the demo flow. No real order is possible. A real workflow must resolve a valid address, use OPEN restaurants, inspect paginated menu/stock, use exact returned item/variant IDs, respect one-restaurant cart semantics, refresh the cart and coupon/amount, list allowed payment methods and request explicit confirmation. Scheduling, faculty approvals and XL Fleet selection are not presumed MCP tools.')
    h('13. Real vs simulated functionality')
    table(['Component','Delivered status'],[
        ('CSV parse + dietary totals','Working local browser prototype; sample count is synthetic; unknown records remain visible/editable.'),('Budget and quantities','Working deterministic arithmetic using fixed illustrative unit-price assumptions; not live availability.'),('MCP restaurant discovery','Code path implemented, credential-gated; no authorized session/token supplied and no live call performed.'),('Menus, cart, coupons, payment, order','Official tool references verified; application has no production connection to these operations.'),('Faculty approval / restaurant acceptance','Simulated browser state; no secure account, email, external decision or partner.'),('Invoice / event report','Downloadable text estimate and report; explicitly not a restaurant GST invoice or real outcome.'),('Tracking / handoff','Simulated status steps and sample PIN; no order ID, driver/GPS or delivery confirmation.')])
    h('14. Business opportunity')
    para('The demand hypothesis is recurring campus occasions with organiser-owned procurement. Swiggy’s strategic fit is a new occasion and a managed large order pathway using the existing Food marketplace and delivery/restaurant network. A potential restaurant benefit is better demand notice and volume visibility; attendee benefit is a more accurate choice. Swiggy has publicly discussed XL bulk-order logistics, but this does not establish available capacity, policy or routing in a specific campus/city [S5]. Swiggy annual reporting provides company-level operating context, not a ClubTab forecast; unit economics must be incremental and include service costs [S6].')
    h('15. Revenue model')
    bullets(['Primary test: normal marketplace monetisation on genuinely incremental event GOV; no special take rate is assumed to exist.','Optional event service fee only if the campus/club accepts it and the policy, UX and tax treatment are approved. Workbook assumes ₹0 fee.','Restaurant-funded sponsored visibility only if transparently labelled and not allowed to override dietary fit or budget. Not in base forecast.','Restaurant event-ready benefits/contracting are a later hypothesis, not enrolled supply.','Repeat club demand reduces acquisition per event; it must be measured, not assumed as retention.'])
    h('16. Unit economics and pilot financial model')
    para('Starter pilot assumption supplied in the brief: 10 clubs × 2 events/month × 60 attendees × ₹120 = ₹144,000 monthly GOV. This is an illustrative arithmetic scenario, not a measured forecast; GOV is not revenue. Workbook separates event GOV, incremental share, monetisation, event-variable costs, contribution, fixed pilot cost and club acquisition cost.')
    table(['Scenario','Clubs × events/mo','Attendees × spend/head','Monthly event GOV','Incremental share','Revenue / month*','Variable contribution / month*','Pilot fixed cost','Net before CAC'],[
        ('Conservative','5 × 1','40 × ₹100','₹20,000','30%','₹480','−₹720','₹15,000','−₹15,720'),
        ('Base (brief start)','10 × 2','60 × ₹120','₹144,000','60%','₹8,640','₹2,600','₹20,000','−₹17,400'),
        ('Optimistic','20 × 3','80 × ₹150','₹720,000','80%','₹69,120','₹49,920','₹30,000','₹19,920')])
    para('*Illustrative assumption: take/monetisation rate 8% / 10% / 12% only on the incremental share. No service fee. Variable costs/event = support/ops ₹150/₹180/₹200 + promo 1%/1%/0.5% of event GOV + payment/support ₹50/₹50/₹60. Excludes Swiggy corporate overhead, taxes, engineering build, delivery-partner cost and any unmodelled operational/failure cost; therefore it is not a complete profitability claim. Base: ₹7,200 event GOV; ₹432 revenue; ₹302 variable cost; ₹130 contribution/event; 20 events = ₹2,600 variable contribution, less ₹20,000 assumed fixed pilot cost = −₹17,400 before CAC. Economics are fragile at low frequency; do not launch on GOV alone.')
    para('Pilot threshold: contribution after all attributable variable costs must be positive per event, incremental share demonstrated against a matched/holdout baseline, no deterioration in fulfilment/diet exceptions, and a believable path to cover fixed product and operations cost. If not, stop or embed as a lightweight group-order workflow.')
    h('17. Competitive analysis')
    para('Detailed table in `docs/COMPETITOR_ANALYSIS.md`. Relevant substitutes: Swiggy Group Ordering, Zomato shared carts, local caterers, campus canteens, registration/event tools, corporate/institutional procurement and bulk-order desks. Group carts compete for easier personal ordering, not necessarily event controls. Caterers may win on fixed menus, staffing and venue setup. Campus vendors may win on proximity. ClubTab must compare total cost, time, dietary incidents and fulfilment reliability—not presume a Swiggy app order is superior.')
    h('18. Technical feasibility')
    para('A low-complexity event orchestrator can be built with Next.js, a tenant-aware API, PostgreSQL and an approved server-side MCP client. The prototype uses browser-local state, simple deterministic CSV parsing and no AI model. AI is not required to classify diets safely; ambiguous records are human-reviewed. Architecture, schema, tool-by-tool status and security constraints are provided in `docs/TECHNICAL_ARCHITECTURE.md` and `database/DATABASE_SCHEMA.sql`.')
    h('19. Implementation roadmap (8 weeks)')
    table(['Weeks','Work','Gate'],[
        ('1–2 · Discovery','Campus survey/interviews; verify procurement policies and actual incumbents; recruit organisers/faculty/restaurants with consent','Proceed only if repeated problem and acceptable process are evidenced'),('3 · Concierge','Manual planner, event quote and fulfilment on 3–5 events; capture time, exceptions and actual costs','Stop if demand/frequency or operational feasibility fails'),('4–5 · Product','Identity/club verification design, secure imports, audit history, event budgets, menu/capacity workflow','Security, privacy, unit economics review'),('6 · Integration','Authorised Swiggy onboarding; read-only search/menu; cart refresh. No schedule assumption','Access, serviceability and test terms confirmed'),('7 · Controlled test','10 clubs target only if recruited; small-order cap; manual restaurant support; opt-in feedback','No real order without separate explicit consent'),('8 · Review','Incrementality, contribution, punctuality, exception and repeat-intent analysis','Scale / iterate / stop decision')])
    h('20. Risks and mitigations')
    table(['Risk','Mitigation / kill switch'],[
        ('No evidence of recurring pain','Collect actual campus sample; if time/failure does not improve, stop standalone product.'),('Order cannibalises existing GOV','Use matched comparison and self-reported prior ordering; count only uplift, not all order value.'),('Bulk capacity / restaurant decline','Acceptance before approval/checkout; quantity/date cut-off, backup choice, clear decline/revision; no promise.'),('Diet/allergy error or cross-contact','No silent imputation; declare unresolved counts; allergen notes restricted; partner confirmation/disclaimer; route to safer alternate/caterer.'),('Late arrival / venue access','No unsupported scheduling claim; confirm feasible delivery window, venue contact and event-side contingency.'),('Faculty rejection','Revision flow recalculates bundle and requires new approval; organizer communicates fallback.'),('MCP auth/whitelist/limits or cart cap','Onboard/verify before pilot; query docs and runtime; handle errors and limit; no blind retry after uncertain order result.'),('Sensitive roster exposure','Minimise identifiers, local processing for MVP, role access, delete raw uploads, encrypt production data.'),('Invoice is not GST-compliant','Use official restaurant invoice feed only; otherwise clearly label expense statement, not tax invoice.'),('Low frequency / thin margins','Pilot in repeat clubs and several event types; include operations and promo costs; kill if contribution stays negative.'),('Confidentiality breach','Private repo and unlisted/private video; competition channel only until Swiggy approval.')])
    h('21. KPIs and success metrics')
    bullets(['Demand: qualified clubs onboarded, events per active club/month, organiser retention/rebook rate.','Workflow: minutes and messages per event vs baseline, percentage of records requiring correction, approval cycle time.','Quality: preference mismatch/complaint rate; missing preference rate before order; accepted capacity and restaurant rejection rate; on-time arrival.','Economics: gross event GOV, measured incremental share, monetised revenue, all-in variable cost/event, contribution/event, CAC and payback.','Trust/operations: refund/cancellation, invoice completeness, privacy incidents, unresolved allergy notes.','Decision: pre-register metric definitions, denominator, observation window and stop conditions; do not use prototype demo numbers as actual KPIs.'])
    h('22. Scalability')
    para('Potential scaling path: one campus with defined venues and 5–10 willing clubs → one local partner cluster → multiple campuses with verified club roles and consistent event playbooks → regional event-ready restaurant capacity → a lightweight Swiggy event-order mode with repeat templates. Scaling is gated by marketplace fulfilment, partner supply and incremental unit economics. Separate “large/served events” that belong to caterers from “delivery-compatible meal boxes” rather than stretching one flow.')
    h('23. Jury objections and answers')
    table(['Likely question','Critical answer'],[
        ('Why not Group Ordering?','Shared cart is downstream. This proposal adds roster-to-approval-to-expense governance; adoption and time saved are not yet validated.'),('Why would organisers switch?','Only if it measurably cuts coordination and improves budget/documentation. Concierge test must establish it.'),('Why would restaurants accept?','Potential demand forecast and structured lead time; no commitments today. Partner capacity acceptance is mandatory.'),('How often is a club buying?','Unknown. Spreadsheet scenarios test frequency 1–3 monthly; survey and pilot must replace this.'),('Is a separate product justified?','Not yet. Start as a light in-app event mode; standalone only if controls require distinct roles and records.'),('Does GOV increase or cannibalise?','Unknown. Incremental share is an explicit sensitivity; matched baseline/holdout required.'),('What about incomplete diets or rejection?','Block final planning until resolved; revision returns to organiser, updates the proposal and resets approval.'),('Can full journey be demonstrated?','The local prototype demonstrates the simulated flow; real MCP, payment/order, restaurant and auth are not connected. No actual order is claimed.')])
    h('24. Critical self-evaluation')
    table(['Criterion','Readiness (1–5)','Reason'],[
        ('Problem relevance','3','Plausible campus job, but no primary observations yet.'),('Originality/differentiation','3','Governance layer differentiates; risk of being a feature bundle around existing group carts.'),('Swiggy fit','4','Food delivery and documented bulk-order precedent; distribution and campus policies unvalidated.'),('Business opportunity','2','Scenario-level only; incremental GOV is unknown.'),('Unit economics','2','Base run-rate does not cover fixed pilot spend; CAC and operations incomplete.'),('Technical feasibility','3','Prototype works; production OAuth, database, role security and supply workflows remain.'),('Prototype quality','4','Interactive end-to-end local demo, transparent mock status.'),('Live MCP','1','Official schemas researched; no authorized credential/test call.'),('Execution readiness','2','Docs/deck/code prepared; mandatory campus validation and team registration/submission logistics need action.')])
    para('Indicative readiness score: 24/45. This is a deliberately conservative internal self-review, not a jury score or forecast. The most important gaps are campus evidence, live MCP access and positive fully loaded economics.')
    h('25. Final recommendation')
    para('Advance only as a tightly scoped, validation-first campus pilot—not as a committed Swiggy roadmap or a claim of profitable bulk ordering. Keep the advantage about event governance and measured organiser outcomes. Use existing Group Ordering/cart primitives where they fit; do not fork consumer checkout. Do not let an attractive prototype outrun evidence, restaurant capacity, food-safety processes or unit economics.')
    h('26. Source register')
    sources=[('[S1] Official Swiggy Food for Thought 2.0 competition page','https://www.foodforthoughtchallenge.in/','Official requirements, eligibility, dates and confidentiality language; accessed 20 Dec 2026.'),('[S2] Swiggy Builders Club — What is Swiggy MCP?','https://mcp.swiggy.com/builders/docs/start/what-is-swiggy-mcp/','Official server overview/access approach; accessed 20 Dec 2026.'),('[S3] Swiggy Builders Club — Authentication and Food tool reference','https://mcp.swiggy.com/builders/docs/start/authenticate/ ; https://mcp.swiggy.com/builders/docs/reference/food/','OAuth 2.1 + PKCE and current tool names/schemas; accessed 20 Dec 2026.'),('[S4] Moneycontrol, Swiggy group ordering launch report (17 Aug 2024)','https://www.moneycontrol.com/news/business/startup/swiggy-launches-group-ordering-feature-that-allows-multiple-people-to-build-the-same-cart-12799594.html','Secondary report of the launch and company-reported early metrics; accessed 20 Dec 2026.'),('[S5] Swiggy, XL Fleet launch press release (5 Oct 2024)','https://www.swiggy.com/corporate/press-release/swiggy-launches-xl-fleet-to-cater-to-bulk-orders-in-the-festive-season/','Company-described Gurugram XL EV deployment and meal count; accessed 20 Dec 2026.'),('[S6] Swiggy Annual Report FY2024–25','https://www.swiggy.com/corporate/investor-relations/reports-and-publications/','Company reporting for broader food-delivery context; accessed 20 Dec 2026.')]
    for title,url,note in sources:
        p=d.add_paragraph();r=p.add_run(title+' — ');r.bold=True;p.add_run(url+'\n'+note)
    d.save(DOCS/'CLUBTAB_BUSINESS_CASE.docx')

def build_xlsx():
    wb=Workbook();ws=wb.active;ws.title='Read me'
    ws.append(['CLUBTAB · UNIT ECONOMICS (ILLUSTRATIVE)']);ws.append(['Editable scenarios; no primary research, Swiggy commercial terms, or restaurant quotes supplied.']);ws.append(['GOV is gross order value, not revenue. Revenue uses incremental GOV × assumed take rate.']);ws.append(['All cells with blue text are editable assumptions; formulas recalculate in Excel/LibreOffice.']);ws.append(['Base pilot is the user-provided starting arithmetic: 10 clubs × 2 × 60 × ₹120 = ₹144,000 monthly GOV.']);ws.append(['Net excludes corporate overhead, delivery-partner cost, taxes, build cost and unmodelled operational/failure cost. Not a profitability claim.'])
    for col,w in {'A':117}.items():ws.column_dimensions[col].width=w
    for row in range(1,7):ws.cell(row,1).alignment=Alignment(wrap_text=True,vertical='top');ws.row_dimensions[row].height=28
    ws['A1'].font=Font(size=16,bold=True,color='FFFFFF');ws['A1'].fill=PatternFill('solid',fgColor='242620');ws.merge_cells('A1:F1')
    sc=wb.create_sheet('Scenarios');heads=['Scenario','Active clubs','Events / club / mo','Attendees / event','₹ / attendee','Event GOV','Monthly events','Monthly GOV','Incremental share','Take rate','Service fee / event','Revenue / event','Revenue / month','Ops/support / event','Promo % GOV','Other variable / event','Variable cost / event','Contribution / event','Contribution / month','Fixed pilot cost / mo','Net before CAC','CAC / club','CAC payback months']
    sc.append(heads)
    vals=[['Conservative',5,1,40,100,None,None,None,.30,.08,0,None,None,150,.01,50,None,None,None,15000,None,1500,None],['Base',10,2,60,120,None,None,None,.60,.10,0,None,None,180,.01,50,None,None,None,20000,None,1000,None],['Optimistic',20,3,80,150,None,None,None,.80,.12,0,None,None,200,.005,60,None,None,None,30000,None,750,None]]
    for r,row in enumerate(vals,2):
        sc.append(row)
        formulas={6:f'=D{r}*E{r}',7:f'=B{r}*C{r}',8:f'=F{r}*G{r}',12:f'=F{r}*I{r}*J{r}+K{r}',13:f'=L{r}*G{r}',17:f'=N{r}+F{r}*O{r}+P{r}',18:f'=L{r}-Q{r}',19:f'=R{r}*G{r}',21:f'=S{r}-T{r}',23:f'=IF(R{r}>0,V{r}/(R{r}*C{r}),"n/a")'}
        for c,f in formulas.items():sc.cell(r,c,f)
    for c in range(1,len(heads)+1):
        cell=sc.cell(1,c);cell.fill=PatternFill('solid',fgColor='242620');cell.font=Font(color='FFFFFF',bold=True,size=9);cell.alignment=Alignment(wrap_text=True,vertical='center')
    sc.row_dimensions[1].height=44;sc.freeze_panes='B2';sc.auto_filter.ref=f'A1:W4'
    for r in range(2,5):
        for c in range(1,24):
            cell=sc.cell(r,c);cell.fill=PatternFill('solid',fgColor='FFF7EF' if r==3 else 'FFFFFF');cell.alignment=Alignment(vertical='center')
            cell.font=Font(size=9,color='1F5AA6' if c in [2,3,4,5,9,10,11,14,15,16,20,22] else '222222')
        for c in [5,6,8,11,12,13,14,16,17,18,19,20,21,22]:sc.cell(r,c).number_format='₹#,##0.00;[Red]-₹#,##0.00'
        for c in [9,10,15]:sc.cell(r,c).number_format='0.0%'
        sc.cell(r,23).number_format='0.0'
    widths=[18,13,18,17,14,14,15,16,16,12,17,17,17,20,14,21,20,19,21,20,20,14,20]
    for i,w in enumerate(widths,1):sc.column_dimensions[get_column_letter(i)].width=w
    sc['A6']='Formula note';sc['B6']='Revenue = event GOV × incremental share × assumed take rate + optional service fee. Contribution = revenue − ops/support − promo − other variable costs.';sc.merge_cells('B6:W6');sc['B6'].alignment=Alignment(wrap_text=True);sc.row_dimensions[6].height=32
    k=wb.create_sheet('Sensitivity');k.append(['Sensitivity test · Base scenario','Value','Note'])
    rows=[['Event GOV / event','=Scenarios!F3','₹ per event'],['Incremental share','=Scenarios!I3','Assumption to validate with holdout'],['Take rate','=Scenarios!J3','Illustrative; no contracted rate'],['Revenue / event','=Scenarios!L3','Incremental-only monetisation'],['Variable cost / event','=Scenarios!Q3','Ops, promo and other variable'],['Contribution / event','=Scenarios!R3','Before fixed pilot cost and CAC'],['Monthly contribution','=Scenarios!S3','20 base-scenario events'],['Monthly fixed pilot cost','=Scenarios!T3','Illustrative only'],['Net before CAC','=Scenarios!U3','Not full profit'],['Break-even events / month','=IF(Scenarios!R3>0,ROUNDUP(Scenarios!T3/Scenarios!R3,0),"No break-even")','Contribution must be positive']]
    for row in rows:k.append(row)
    for c in range(1,4):k.cell(1,c).fill=PatternFill('solid',fgColor='242620');k.cell(1,c).font=Font(bold=True,color='FFFFFF')
    k.column_dimensions['A'].width=37;k.column_dimensions['B'].width=23;k.column_dimensions['C'].width=55
    for r in range(2,k.max_row+1):
        for c in range(1,4):k.cell(r,c).alignment=Alignment(wrap_text=True,vertical='center');k.cell(r,c).border=Border(bottom=Side(style='hair',color='DDDDD5'))
    wb.calculation.fullCalcOnLoad=True;wb.calculation.forceFullCalc=True;wb.calculation.calcMode='auto'
    wb.save(DOCS/'UNIT_ECONOMICS.xlsx')

# PowerPoint helpers
BG=PRGB(248,248,245); INK=PRGB(37,38,33); MUTED=PRGB(115,116,108); OR=PRGB(252,128,25); PALE=PRGB(255,244,232); GREEN=PRGB(45,128,82); WHITE=PRGB(255,255,255)
def textbox(slide,x,y,w,h,text,size=12,color=INK,bold=False,font='Aptos',align=PP_ALIGN.LEFT):
    sh=slide.shapes.add_textbox(PI(x),PI(y),PI(w),PI(h));tf=sh.text_frame;tf.clear();tf.word_wrap=True
    for i,line in enumerate(text.split('\n')):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph();p.text=line;p.alignment=align;p.space_after=PPT(3)
        for r in p.runs:r.font.name=font;r.font.size=PPT(size);r.font.bold=bold;r.font.color.rgb=color
    return sh
def rect(slide,x,y,w,h,fill,rad=True,line=None):
    sh=slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if rad else MSO_SHAPE.RECTANGLE,PI(x),PI(y),PI(w),PI(h));sh.fill.solid();sh.fill.fore_color.rgb=fill;sh.line.color.rgb=line or fill;return sh
def title(slide,kicker,headline,sub=None):
    textbox(slide,.55,.25,12.2,.23,kicker.upper(),8,OR,True)
    textbox(slide,.55,.53,12.2,.55,headline,24,INK,True)
    if sub:textbox(slide,.58,1.08,12,.3,sub,10,MUTED)
def footer(slide,n):textbox(slide,.55,7.18,11.9,.18,'CLUBTAB · INDEPENDENT CONCEPT  |  Competition material — do not publish without Swiggy approval',7,MUTED);textbox(slide,12.35,7.15,.4,.2,str(n).zfill(2),8,OR,True,align=PP_ALIGN.RIGHT)
def build_ppt():
    prs=Presentation();prs.slide_width=PI(13.333);prs.slide_height=PI(7.5);blank=prs.slide_layouts[6]
    # 1 Campus insight
    s=prs.slides.add_slide(blank);s.background.fill.solid();s.background.fill.fore_color.rgb=BG;title(s,'01 / Campus insight','The hidden work behind every college event meal.','An event meal is a procurement workflow—not just a shared cart.')
    rect(s,.58,1.62,8.1,2.18,WHITE);textbox(s,.83,1.82,7.6,.25,'TODAY · A WORKING HYPOTHESIS TO VALIDATE ON CAMPUS',8,MUTED,True)
    steps=[('01','RSVP export'),('02','Diet count'),('03','Menu quotes'),('04','Budget + approval'),('05','Delivery + invoice')]
    for i,(n,lab) in enumerate(steps):
        x=.83+i*1.52;rect(s,x,2.3,1.27,.89,PALE);textbox(s,x+.1,2.40,1.05,.18,n,8,OR,True);textbox(s,x+.1,2.68,1.1,.35,lab,9,INK,True)
        if i<4:textbox(s,x+1.31,2.54,.18,.25,'→',12,OR,True,align=PP_ALIGN.CENTER)
    textbox(s,.85,3.38,7.55,.25,'WhatsApp  ·  spreadsheet  ·  calls  ·  payment screenshots  ·  manual reconciliation',9,MUTED)
    rect(s,8.92,1.62,3.82,2.18,PALE);textbox(s,9.18,1.86,3.28,.23,'WHY THE ORGANISER CARRIES THE RISK',8,OR,True)
    textbox(s,9.18,2.26,3.25,1.2,'Headcount drift\nDietary exceptions\nBudget approvals\nRestaurant capacity\nInvoice follow-up',13,INK,True)
    rect(s,.58,4.05,12.16,1.7,INK);textbox(s,.86,4.31,11.5,.24,'PRIMARY RESEARCH · HONEST STATUS',9,OR,True);textbox(s,.86,4.68,11.5,.46,'0 campus responses collected in this package. The official brief requires campus-level validation; survey/interview protocol is ready, but evidence is still a submission blocker.',14,WHITE,True);textbox(s,.88,5.31,11.4,.24,'No organiser quote, incident rate or time-saved claim is fabricated.',9,PRGB(220,220,212))
    textbox(s,.62,6.13,12,.6,'Evidence to collect now: 8 organisers · 2 faculty · 2 restaurants · actual workflow time · count/diet exceptions · approval + reimbursement friction. Sample target, not completed research.',10,MUTED);footer(s,1)
    # 2 solution
    s=prs.slides.add_slide(blank);s.background.fill.solid();s.background.fill.fore_color.rgb=BG;title(s,'02 / Proposed solution','ClubTab: from event requirement to approved food order.','An organiser control plane that can hand off to existing Swiggy commerce primitives.')
    flow=[('1','CREATE EVENT','date · venue · cap'),('2','IMPORT ROSTER','counts · unknowns'),('3','PLAN BUNDLES','diet · price · fit'),('4','FACULTY REVIEW','fixed proposal'),('5','SWIGGY CART','only after checks'),('6','CLOSE OUT','handoff · expense')]
    for i,(n,a,b) in enumerate(flow):
        x=.58+i*2.11;rect(s,x,1.82,1.88,1.38,WHITE);textbox(s,x+.15,1.96,1.55,.2,'STEP '+n,8,OR,True);textbox(s,x+.15,2.29,1.62,.28,a,9,INK,True);textbox(s,x+.15,2.70,1.58,.25,b,8,MUTED)
        if i<5:textbox(s,x+1.88,2.37,.2,.25,'→',12,OR,True,align=PP_ALIGN.CENTER)
    rect(s,.58,3.64,5.98,2.34,PALE);textbox(s,.86,3.87,5.3,.25,'WHY NOT JUST GROUP ORDER?',10,OR,True);textbox(s,.86,4.26,5.23,1.3,'Group Ordering coordinates individual cart input.\nClubTab governs the event: roster-derived count, unresolved diet fields, spend cap, authorised approval, capacity check, event record and expense close-out.',12,INK,True)
    rect(s,6.77,3.64,5.97,2.34,WHITE);textbox(s,7.05,3.87,5.3,.25,'DIFFERENTIATION HYPOTHESIS',10,GREEN,True);textbox(s,7.05,4.26,5.2,1.23,'One accountable organiser owns the food outcome. Keep Group Order as a downstream choice for simpler events. Start as a lightweight Swiggy event mode—not another standalone cart.',12,INK,True)
    textbox(s,.63,6.25,12,.35,'MCP can discover restaurants/menus and manage cart/order tools; the prototype currently does not place orders or claim a live call.',9,MUTED);footer(s,2)
    # 3 prototype screenshot
    s=prs.slides.add_slide(blank);s.background.fill.solid();s.background.fill.fore_color.rgb=BG;title(s,'03 / User journey & prototype','One event. One dashboard. Complete food management.','Actual running prototype screens · demo data · no live Swiggy menu or order.')
    imgs=[ASSET/'screenshots/03-dietary-analysis.png',ASSET/'screenshots/04-food-planner.png']
    for i,img in enumerate(imgs):
        if img.exists():
            x=.58+i*6.16
            s.shapes.add_picture(str(img),PI(x),PI(1.58),width=PI(5.98),height=PI(4.15))
            textbox(s,x,5.83,5.94,.26,['CSV → dietary counts → human correction','Budget-aware simulated alternatives · quantity × price'][i],9,INK,True)
    rect(s,.58,6.28,12.15,.55,INK);textbox(s,.82,6.43,11.7,.2,'DEMO STATUS  |  Approval, invoice, tracking, handoff and report are simulated. MCP code path is credential-gated; no authorized token was provided.',9,WHITE,True);footer(s,3)
    # 4 impact / economics
    s=prs.slides.add_slide(blank);s.background.fill.solid();s.background.fill.fore_color.rgb=BG;title(s,'04 / Business impact','Turn campus events into repeatable, higher-intent food occasions.','All financial numbers below are model assumptions—not observed demand or promised Swiggy revenue.')
    rect(s,.58,1.62,4.15,4.78,INK);textbox(s,.88,1.92,3.45,.24,'BASE PILOT · STARTING ASSUMPTION',8,OR,True);textbox(s,.88,2.34,3.5,.7,'₹1.44L',30,WHITE,True);textbox(s,.9,3.02,3.4,.46,'monthly event GOV\n10 clubs × 2 × 60 × ₹120',11,WHITE,True);textbox(s,.9,3.98,3.4,1.45,'GOV ≠ revenue\n60% incremental share (assumed)\n10% take on incremental GOV (assumed)\n₹8,640 revenue/mo (model)\n₹2,600 variable contribution/mo',10,PRGB(228,228,218))
    rect(s,4.98,1.62,7.75,2.08,WHITE);textbox(s,5.28,1.88,7.1,.24,'VALUE EXCHANGE · TO TEST',9,OR,True)
    cols=[('ORGANISER','less manual coordination'),('STUDENT','more accurate meal mix'),('RESTAURANT','demand + lead-time visibility'),('SWIGGY','incremental occasion')]
    for i,(a,b) in enumerate(cols):
        x=5.3+i*1.81;textbox(s,x,2.35,1.6,.23,a,8,INK,True);textbox(s,x,2.69,1.58,.63,b,9,MUTED)
    rect(s,4.98,3.94,7.75,2.46,PALE);textbox(s,5.28,4.19,7.1,.24,'UNIT ECONOMICS · BASE CASE · ILLUSTRATIVE',9,OR,True);textbox(s,5.3,4.66,6.9,.47,'₹7,200 GOV / event  →  ₹432 revenue  →  ₹302 variable cost  →  ₹130 contribution / event',11,INK,True);textbox(s,5.3,5.3,6.9,.72,'20 events/month = ₹2,600 contribution; less assumed ₹20,000 fixed pilot cost = −₹17,400 before CAC. Conservative case is loss-making. Full costs and incrementality need validation.',10,MUTED)
    textbox(s,.65,6.63,12,.2,'Future optional monetisation: incremental marketplace commission; service fee / sponsored placement only after policy and willingness-to-pay tests.',8,MUTED);footer(s,4)
    # 5 execution
    s=prs.slides.add_slide(blank);s.background.fill.solid();s.background.fill.fore_color.rgb=BG;title(s,'05 / Execution & scalability','One campus to a scalable campus-commerce network.','Validate the workflow and contribution before committing to a standalone product.')
    roadmap=[('W1–2','RESEARCH','8 organisers · 2 faculty\n2 restaurants · consented'),('W3','CONCIERGE','3–5 event tests\nmanual service baseline'),('W4–5','BUILD','roles · privacy · audit\nbudget + supply checks'),('W6','INTEGRATE','approved MCP access\nread-only first'),('W7–8','DECIDE','pilot metrics\nscale · iterate · stop')]
    for i,(w,a,b) in enumerate(roadmap):
        x=.58+i*2.44;rect(s,x,1.74,2.18,1.42,WHITE);textbox(s,x+.15,1.91,1.8,.18,w,8,OR,True);textbox(s,x+.15,2.22,1.9,.22,a,9,INK,True);textbox(s,x+.15,2.59,1.9,.46,b,8,MUTED)
    rect(s,.58,3.56,5.92,2.44,PALE);textbox(s,.85,3.83,5.2,.23,'SUCCESS METRICS',9,GREEN,True);textbox(s,.85,4.19,5.1,1.46,'• organiser minutes & approval cycle\n• dietary exceptions / on-time delivery\n• restaurant acceptance & rebook rate\n• incremental GOV vs baseline\n• contribution after variable cost/event',11,INK,True)
    rect(s,6.76,3.56,5.97,2.44,INK);textbox(s,7.03,3.83,5.25,.23,'NON-NEGOTIABLE GATES',9,OR,True);textbox(s,7.03,4.19,5.18,1.47,'Campus research is mandatory and missing today.\nNo restaurant or Swiggy MCP access is secured.\nNo scheduled delivery capability is assumed.\nKeep repo/video private until Swiggy approves sharing.\nStop if measured incrementality or economics fail.',10,WHITE,True)
    textbox(s,.63,6.39,12,.3,'Jury view: strong workflow distinction; weak primary evidence, live MCP proof and current fully loaded economics. Resolve before scale.',9,MUTED);footer(s,5)
    prs.save(PRES/'CLUBTAB_PRESENTATION.pptx')

if __name__=='__main__':
    build_docx();build_xlsx();build_ppt();print('created',DOCS/'CLUBTAB_BUSINESS_CASE.docx',DOCS/'UNIT_ECONOMICS.xlsx',PRES/'CLUBTAB_PRESENTATION.pptx')

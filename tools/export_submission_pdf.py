from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import ImageReader
from pathlib import Path
import textwrap
R=Path(__file__).resolve().parents[1]; OUT=R/'presentation'/'CLUBTAB_PRESENTATION.pdf'; W,H=960,540
BG=HexColor('#F8F8F5');INK=HexColor('#252621');MUTED=HexColor('#73746C');OR=HexColor('#FC8019');PALE=HexColor('#FFF4E8');GREEN=HexColor('#2D8052')
c=canvas.Canvas(str(OUT),pagesize=(W,H))
def rect(x,y,w,h,fill,r=8):c.setFillColor(fill);c.roundRect(x,y,w,h,r,fill=1,stroke=0)
def lines(x,y,text,size=11,color=INK,bold=False,maxchars=88,leading=None):
    c.setFillColor(color);c.setFont('Helvetica-Bold' if bold else 'Helvetica',size);lead=leading or size*1.33
    for block in text.split('\n'):
        wrapped=textwrap.wrap(block,maxchars) or ['']
        for line in wrapped:c.drawString(x,y,line);y-=lead
    return y
def header(kicker,head,sub):
    lines(42,510,kicker.upper(),8,OR,True);lines(42,480,head,24,INK,True,82,27);lines(44,450,sub,10,MUTED,False,120,13)
def footer(n):
    lines(42,18,'CLUBTAB · INDEPENDENT CONCEPT  |  Competition material — do not publish without Swiggy approval',7,MUTED);c.setFillColor(OR);c.setFont('Helvetica-Bold',8);c.drawRightString(924,18,str(n).zfill(2));c.showPage()
# 1
c.setFillColor(BG);c.rect(0,0,W,H,fill=1,stroke=0);header('01 / Campus insight','The hidden work behind every college event meal.','An event meal is a procurement workflow—not just a shared cart.')
rect(42,262,585,153,white);lines(61,391,'TODAY · A WORKING HYPOTHESIS TO VALIDATE ON CAMPUS',8,MUTED,True)
steps=['RSVP export','Diet count','Menu quotes','Budget + approval','Delivery + invoice']
for i,label in enumerate(steps):
    x=60+i*111;rect(x,306,99,62,PALE,7);lines(x+8,351,f'0{i+1}',8,OR,True);lines(x+8,328,label,8,INK,True,18,10)
    if i<4:lines(x+100,331,'→',12,OR,True)
lines(61,282,'WhatsApp · spreadsheet · calls · payment screenshots · manual reconciliation',8,MUTED)
rect(645,262,273,153,PALE);lines(664,390,'WHY THE ORGANISER CARRIES THE RISK',8,OR,True);lines(664,359,'Headcount drift\nDietary exceptions\nBudget approvals\nRestaurant capacity\nInvoice follow-up',12,INK,True,35,18)
rect(42,145,876,91,INK);lines(64,216,'PRIMARY RESEARCH · HONEST STATUS',9,OR,True);lines(64,188,'0 campus responses collected. The official brief requires campus-level validation; survey/interview protocol is ready, but evidence is a submission blocker.',12,white,True,114,16);lines(64,158,'No organiser quote, incident rate or time-saved claim is fabricated.',9,HexColor('#DCDCD4'))
lines(44,112,'Evidence to collect: 8 organisers · 2 faculty · 2 restaurants · actual workflow time · count/diet exceptions · approval + reimbursement friction. Target only, not completed research.',9,MUTED,False,133,12);footer(1)
#2
c.setFillColor(BG);c.rect(0,0,W,H,fill=1,stroke=0);header('02 / Proposed solution','ClubTab: from event requirement to approved food order.','An organiser control plane that can hand off to existing Swiggy commerce primitives.')
flow=[('CREATE EVENT','date · venue · cap'),('IMPORT ROSTER','counts · unknowns'),('PLAN BUNDLES','diet · price · fit'),('FACULTY REVIEW','fixed proposal'),('SWIGGY CART','after checks'),('CLOSE OUT','handoff · expense')]
for i,(a,b) in enumerate(flow):
    x=42+i*147;rect(x,335,132,78,white);lines(x+10,395,f'STEP {i+1}',7,OR,True);lines(x+10,373,a,8,INK,True);lines(x+10,352,b,8,MUTED)
    if i<5:lines(x+133,365,'→',12,OR,True)
rect(42,154,429,151,PALE);lines(62,279,'WHY NOT JUST GROUP ORDER?',9,OR,True);lines(62,253,'Group Ordering coordinates individual cart input. ClubTab governs the event: roster count, unresolved diet fields, spend cap, authorised approval, capacity check, event record and expense close-out.',11,INK,True,61,16)
rect(489,154,429,151,white);lines(510,279,'DIFFERENTIATION HYPOTHESIS',9,GREEN,True);lines(510,253,'One accountable organiser owns the food outcome. Keep Group Order downstream for simpler events. Start as a lightweight Swiggy event mode—not another standalone cart.',11,INK,True,60,16)
lines(44,120,'MCP can discover restaurants/menus and manage cart/order tools; this prototype does not place orders or claim a live call.',9,MUTED);footer(2)
#3
c.setFillColor(BG);c.rect(0,0,W,H,fill=1,stroke=0);header('03 / User journey & prototype','One event. One dashboard. Complete food management.','Actual running prototype screens · demo data · no live Swiggy menu or order.')
for i,path in enumerate([R/'assets/screenshots/03-dietary-analysis.png',R/'assets/screenshots/04-food-planner.png']):
    if path.exists():
        x=42+i*445;y=85;w=427;h=296
        c.setFillColor(white);c.roundRect(x-2,y-2,w+4,h+4,5,fill=1,stroke=0);c.drawImage(ImageReader(str(path)),x,y,width=w,height=h,preserveAspectRatio=True,anchor='c',mask='auto')
        lines(x,y-15,['CSV → dietary counts → human correction','Budget-aware simulated alternatives · quantity × price'][i],8,INK,True,64)
rect(42,44,876,24,INK,4);lines(54,53,'DEMO STATUS  |  Approval, invoice, tracking and handoff simulated. MCP is credential-gated; no authorised token was provided.',8,white,True,130,10);footer(3)
#4
c.setFillColor(BG);c.rect(0,0,W,H,fill=1,stroke=0);header('04 / Business impact','Turn campus events into repeatable, higher-intent food occasions.','All financial numbers below are assumptions—not observed demand or promised Swiggy revenue.')
rect(42,130,295,280,INK);lines(64,381,'BASE PILOT · STARTING ASSUMPTION',8,OR,True);lines(64,331,'₹1.44L',30,white,True);lines(64,294,'monthly event GOV\n10 clubs × 2 × 60 × ₹120',11,white,True,38,17);lines(64,228,'GOV ≠ revenue\n60% incremental share (assumed)\n10% take on incremental GOV\n₹8,640 revenue/month (model)\n₹2,600 variable contribution/month',10,HexColor('#E4E4DA'),False,42,18)
rect(360,282,558,128,white);lines(382,382,'VALUE EXCHANGE · TO TEST',9,OR,True)
for i,(a,b) in enumerate([('ORGANISER','less manual coordination'),('STUDENT','more accurate meal mix'),('RESTAURANT','demand visibility'),('SWIGGY','incremental occasion')]):
    x=382+i*132;lines(x,348,a,8,INK,True);lines(x,326,b,8,MUTED,False,19,11)
rect(360,130,558,133,PALE);lines(382,237,'UNIT ECONOMICS · BASE CASE · ILLUSTRATIVE',9,OR,True);lines(382,210,'₹7,200 GOV → ₹432 revenue → ₹302 variable cost → ₹130 contribution / event',10,INK,True,82,13);lines(382,178,'20 events/month = ₹2,600 contribution; less ₹20,000 assumed fixed pilot cost = −₹17,400 before CAC. Conservative case is loss-making. Full costs/incrementality need validation.',9,MUTED,False,92,12)
lines(44,94,'Future: incremental marketplace monetisation; fee/sponsored placement only after policy and willingness-to-pay tests.',8,MUTED);footer(4)
#5
c.setFillColor(BG);c.rect(0,0,W,H,fill=1,stroke=0);header('05 / Execution & scalability','One campus to a scalable campus-commerce network.','Validate workflow and contribution before committing to a standalone product.')
road=[('W1–2','RESEARCH','8 organisers · 2 faculty\n2 restaurants'),('W3','CONCIERGE','3–5 event tests\nmanual baseline'),('W4–5','BUILD','roles · privacy · audit\nbudget + supply'),('W6','INTEGRATE','approved MCP access\nread-only first'),('W7–8','DECIDE','pilot metrics\nscale · iterate · stop')]
for i,(w,a,b) in enumerate(road):
    x=42+i*177;rect(x,334,159,78,white);lines(x+11,392,w,8,OR,True);lines(x+11,370,a,8,INK,True);lines(x+11,349,b,8,MUTED,False,26,10)
rect(42,155,429,151,PALE);lines(62,279,'SUCCESS METRICS',9,GREEN,True);lines(62,253,'• organiser minutes + approval cycle\n• dietary exceptions / on-time delivery\n• restaurant acceptance + rebook rate\n• incremental GOV vs baseline\n• contribution after variable cost/event',10,INK,True,60,15)
rect(489,155,429,151,INK);lines(510,279,'NON-NEGOTIABLE GATES',9,OR,True);lines(510,253,'Campus research is mandatory and missing today.\nNo restaurant or MCP access is secured.\nNo scheduled delivery capability is assumed.\nKeep repo/video private until approval.\nStop if incrementality or economics fail.',9,white,True,63,14)
lines(44,119,'Jury view: strong workflow distinction; weak primary evidence, live MCP proof and fully loaded economics. Resolve before scale.',9,MUTED);footer(5)
c.save();print('created',OUT)

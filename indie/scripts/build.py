import json,csv,statistics as st,sys
sys.path.insert(0,'.')
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
import comps, suppliers
P=comps.P; D="2026-11-01"; OUT="/workspace/artifacts/indie/"
hf=Font(bold=True,color="FFFFFF"); hfill=PatternFill("solid",fgColor="1F4E78")
estF=PatternFill("solid",fgColor="FFF2CC"); altF=PatternFill("solid",fgColor="EDEDED"); condF=PatternFill("solid",fgColor="DDEBF7"); sglF=PatternFill("solid",fgColor="FCE4D6")
redF=PatternFill("solid",fgColor="F8CBAD"); grnF=PatternFill("solid",fgColor="C6EFCE")
W=lambda ws,r,c,v:ws.cell(row=r,column=c,value=v)
def hdr(ws,r,H):
    for i,h in enumerate(H,1):
        c=W(ws,r,i,h); c.font=hf; c.fill=hfill; c.alignment=Alignment(wrap_text=True,vertical="top")
def stat(pts,est):
    pts=[x for x in pts if x]
    if not pts: return dict(n=0,mn=None,med=est,mx=None,conf="ESTIMATE – no online price found",pts=[])
    v=[x[1] for x in pts]; med=round(st.median(v),2)
    snip=all(x[3]=="S" for x in pts)
    if len(pts)==1: conf="SINGLE-SOURCE – low confidence"
    elif len(pts)==2: conf="2 sources – medium confidence"
    else: conf=f"{len(pts)} sources – median"
    if snip: conf+=" (search-listing prices only)"
    return dict(n=len(pts),mn=min(v),med=med,mx=max(v),conf=conf,pts=pts)
wb=Workbook(); ws0=wb.active; ws0.title="Summary"
H=["#","Component","Specification","Scope","Cost type","Unit","Qty","# price sources","Min ZAR","Median unit ZAR (cost base)","Max ZAR","Confidence","Markup eligible?","Line total – median base","Line @ +15%","Line @ +17.5%","Line @ +20%","Supplier price points (incl VAT)","Source URLs","Date checked","Notes / alternatives"]
widths=[4,36,30,12,14,7,6,8,11,13,11,26,9,14,14,14,14,60,60,11,50]
refs={}; ptsrows=[]; calc={}
for name,(title,rows) in P.items():
    ws=wb.create_sheet(name)
    W(ws,1,1,f"Phase {name.split()[0]} – {title}").font=Font(bold=True,size=13)
    W(ws,2,1,"Prices incl. VAT (ex-VAT listings grossed up ×1.15). Cost base = MEDIAN across suppliers. Markup applies to parts & materials only (Cost type = Material); services, hire, labour and delivery carry 0%. Yellow = ESTIMATE; orange = single source; blue = Conditional; grey = Alternative (qty 0, not counted).")
    hdr(ws,4,H); r=5; calc[name]=[]
    for n,(comp,spec,unit,qty,sc,ct,pts,est,notes) in enumerate(rows,1):
        s=stat(pts,est); elig="Y" if ct=="Material" else "N"
        ptxt="; ".join(f"{x[0]}: R{x[1]:,.2f}{' [listing]' if x[3]=='S' else ''}{' ('+x[4]+')' if x[4] else ''}" for x in s['pts'])
        urls="\n".join(x[2] for x in s['pts'] if x[2])
        scl={"Alternative":"Alternative (qty 0)"}.get(sc,sc)
        vals=[n,comp,spec,scl,ct,unit,qty,s['n'],s['mn'],s['med'],s['mx'],s['conf'],elig,None,None,None,None,ptxt,urls,D,notes]
        for i,v in enumerate(vals,1): W(ws,r,i,v).alignment=Alignment(wrap_text=True,vertical="top")
        W(ws,r,14,f"=J{r}*G{r}")
        for col,m in ((15,1.15),(16,1.175),(17,1.2)): W(ws,r,col,f'=IF(M{r}="Y",N{r}*{m},N{r})')
        for col in (9,10,11,14,15,16,17): ws.cell(row=r,column=col).number_format='#,##0.00'
        f= altF if sc=="Alternative" else (estF if s['n']==0 else (sglF if s['n']==1 else (condF if sc=="Conditional" else None)))
        if f:
            for i in range(1,22): ws.cell(row=r,column=i).fill=f
        for x in s['pts']: ptsrows.append((name,comp,x[0],x[1],"Search-listing / snippet (lower confidence)" if x[3]=="S" else "Product page / harvested",x[2],x[4],D))
        base=(s['med'] or 0)*qty; mk=lambda m: base*(m if elig=="Y" else 1)
        calc[name].append(dict(comp=comp,sc=sc,ct=ct,n=s['n'],base=base,m15=mk(1.15),m175=mk(1.175),m20=mk(1.2),conf=s['conf'],med=s['med'],qty=qty))
        r+=1
    last=r-1; R=lambda c:f"{c}5:{c}{last}"
    r+=1; refs[name]={}
    for lab,key,extra in [("Base – median subtotal","Base",""),("Base – of which ESTIMATES","Base",f',{R("H")},0'),("Conditional – median subtotal","Conditional","")]:
        W(ws,r,12,lab).font=Font(bold=True)
        for col in (14,15,16,17):
            L=get_column_letter(col); c=W(ws,r,col,f'=SUMIFS({R(L)},{R("D")},"{key}"{extra})'); c.font=Font(bold=True); c.number_format='#,##0.00'
        refs[name][lab]=r; r+=1
    for i,w in enumerate(widths,1): ws.column_dimensions[get_column_letter(i)].width=w
    ws.freeze_panes="C5"
# Maintenance package
MP=json.load(open('cs_verify.json')); cs={u:float(p) for u,code,p,t in MP}
import html
csname={u:html.unescape(t) for u,code,p,t in MP}
TIERS={"Essential":["eco-wash-liquid-laundry-1l","zap-it-ultra-cleaner-750ml","zap-it-kitchen-all-purpose-750ml","zap-it-tile-floor-cleaner-1l"]}
TIERS["Standard"]=TIERS["Essential"]+["orange-oil-all-purpose-cleaner-1-litre","nu-flush-750","sodium-bicarbonate-2kg","weeds-750ml"]
TIERS["Complete"]=["eco-wash-liquid-laundry-wash-5-litre","ultra-extreme-all-purpose-cleaner-5l","zap-it-kitchen-all-purpose-cleaner-5l","zap-it-tile-floor-cleaner-1l","orange-oil-all-purpose-cleaner-5-litre","handy-andy","nu-flush-750","sodium-bicarbonate-2kg","weeds-5-litre","one-shot-mould","solar-panel-cleaner-1l","natural-hand-body-wash"]
ADDON=["eco-wash-laundry-liquid-1-litre","steri-clean-5l"]
def U(k): return [u for u in cs if k in u][0]
wm=wb.create_sheet("Maintenance Package")
W(wm,1,1,"MAINTENANCE PACKAGE – The Clean Shop (Plettenberg Bay maker), cleanshop.co.za").font=Font(bold=True,size=13)
W(wm,2,1,"Single source: listed retail = cost base (no median). Markup 15–20% on product only. Courier is separate and NOT marked up. All prices and URLs verified on cleanshop.co.za 2026-11-01 (HTTP 200, price read from page). No VAT/courier/trade discount included.")
MH=["Tier","Product","Retail ZAR (cost base)","Qty","Line retail","@ +15%","@ +17.5%","@ +20%","Verified","Product URL","Notes"]
r=4; mprefs={}; mcalc={}
NOTES={"eco-wash-liquid-laundry-1l":"Only product stating 'grey water safe'","zap-it-kitchen-all-purpose-cleaner-5l":"Septic-safe claim","orange-oil-all-purpose-cleaner-5-litre":"","eco-wash-laundry-liquid-1-litre":"Phosphate-free; not grey-water-safe claim","steri-clean-5l":"Septic-safe claim"}
for tier,keys in list(TIERS.items())+[("Add-on options (not in tiers)",ADDON)]:
    W(wm,r,1,tier).font=Font(bold=True); r+=1; hdr(wm,r,MH); r+=1; s0=r
    for k in keys:
        u=U(k); vals=[tier,csname[u],cs[u],1,f"=C{r}*D{r}",f"=E{r}*1.15",f"=E{r}*1.175",f"=E{r}*1.2","Yes – "+D,u,next((v for kk,v in NOTES.items() if kk in u),"")]
        for i,v in enumerate(vals,1): W(wm,r,i,v)
        wm.cell(row=r,column=10).hyperlink=u
        for c in range(3,9): wm.cell(row=r,column=c).number_format='#,##0.00'
        r+=1
    W(wm,r,2,f"{tier} total").font=Font(bold=True)
    for c in range(5,9):
        L=get_column_letter(c); x=W(wm,r,c,f"=SUM({L}{s0}:{L}{r-1})"); x.font=Font(bold=True); x.number_format='#,##0.00'
    mprefs[tier]=r; tot=sum(cs[U(k)] for k in keys); mcalc[tier]=tot
    W(wm,r,9,"Target matched" if tier=="Essential" and tot==283 or tier=="Standard" and tot==582 or tier=="Complete" and tot==2071 else "")
    r+=1
    W(wm,r,2,"Courier (separate, unmarked)"); W(wm,r,3,"TBC – quote at order"); r+=2
W(wm,r,1,"Gaps: no potable-tank cleaning/disinfection product and no biological septic/greywater dosing product in Clean Shop range; do not market any item for use inside a drinking-water tank. Source: /workspace/artifacts/ecomax_storefront/clean_shop_shortlist.md")
for i,w in enumerate([22,44,14,6,12,12,12,12,16,70,40],1): wm.column_dimensions[get_column_letter(i)].width=w
# Budget groups
TARGETS=[("Rainwater harvesting (Phases 1–4)",["1 Site Prep","2 Plinths & Walls","3 Subsoil Drainage","4 Roof & Rainwater"],100000),
("Header tanks & distribution (Phases 5–6)",["5 Borehole","6 Header Tank"],40000),
("Wastewater/Water treatment (Phase 7) – see flag",["7 Water Treatment"],120000),
("Irrigation (Phase 8)",["8 Irrigation"],30000),
("Fire suppression (Phase 9)",["9 Fire Suppression"],60000),
("Electrical + Monitoring (Phases 10–11, no anchor)",["10 Electrical","11 Monitoring"],None)]
# Summary sheet
ws=ws0
W(ws,1,1,"EcoMate Water Independence System – 30 Lismore Ave, Plettenberg Bay – Components inventory (manual install, no crane)").font=Font(bold=True,size=13)
W(ws,2,1,f"Prices checked {D}. Cost base = median across SA online suppliers (incl VAT). Markup on parts & materials only; services/hire/labour/delivery at cost. Labour for installation NOT included. Original proposal R601,120.")
SH=["Phase","Base median subtotal","of which ESTIMATES","Base @ +15%","Base @ +17.5%","Base @ +20%","Conditional (median)","Conditional @ +20%"]
hdr(ws,4,SH); r=5; prow={}
for name in P:
    sh=f"'{name}'"; rr=refs[name]
    W(ws,r,1,f"Phase {name}")
    for j,f in enumerate([f"={sh}!N{rr['Base – median subtotal']}",f"={sh}!N{rr['Base – of which ESTIMATES']}",f"={sh}!O{rr['Base – median subtotal']}",f"={sh}!P{rr['Base – median subtotal']}",f"={sh}!Q{rr['Base – median subtotal']}",f"={sh}!N{rr['Conditional – median subtotal']}",f"={sh}!Q{rr['Conditional – median subtotal']}"],2):
        W(ws,r,j,f).number_format='#,##0'
    prow[name]=r; r+=1
W(ws,r,1,"Maintenance Package – Essential tier (Clean Shop)")
for j,L in ((2,"E"),(4,"F"),(5,"G"),(6,"H")): W(ws,r,j,f"='Maintenance Package'!{L}{mprefs['Essential']}").number_format='#,##0'
W(ws,r,7,"Standard / Complete: see Maintenance Package sheet (optional upsell)"); mrow=r; r+=1
W(ws,r,1,"TOTAL (phases + Essential maintenance)").font=Font(bold=True)
for j in range(2,9):
    L=get_column_letter(j); c=W(ws,r,j,f"=SUM({L}5:{L}{r-1})"); c.font=Font(bold=True); c.number_format='#,##0'
r+=3
W(ws,r,1,"Budget anchors – see 'Budget Flags' sheet for OVER/WITHIN at 15% and 20%.").font=Font(bold=True); r+=1
for t in ["KEY CAVEATS:",
"1. Brief says 'wastewater ~R120k'; inventory Phase 7 covers WATER treatment (brackish RO for borehole EC 595 mS/m). A true sewage/greywater package plant (Biorock/Eco Tanks/Big Red) is quote-only, ~R100k+ – clarify scope.",
"2. Spec Scraper DB (/workspace/artifacts/spec_scraper, checked 2026-11-01) used as extra source; its flagged outliers excluded: Brits Bros HDPE 50 mm R284.52/m, Plumblink HDPE 110 mm R201.64/m, M Bond Grundfos SQ 3-55 R27,676, Leroy Merlin JoJo 10 kL low-profile R28,399, Builders Merchant Loffelstein R145; Takealot items it flagged HIGH/LOW also excluded.",
"3. Prices tagged [listing] come from search listings/snippets – lower confidence; single-source items shaded orange; ESTIMATES (no online price) shaded yellow and still included at estimate value.",
"4. Many lowest prices are Gauteng web shops – delivery to Plett is extra (unmarked). Local pricing: BUCO Plett/Knysna, Builders Express Knysna, P.I.P.S. Plett, Sprinklers for Africa, DenRon.",
"5. Retaining wall quantities (20 m² face) are assumptions; walls >1.5 m need an engineer.",
"6. Fire: basic wildfire point materials are well under R60k; R60k+ buys a permanent roof-saturation system (Vulcan, from R50k – Alternative row)."]:
    W(ws,r,1,t); r+=1
for i,w in enumerate([52,16,14,14,14,14,16,16],1): ws.column_dimensions[get_column_letter(i)].width=w
# Budget Flags
wf=wb.create_sheet("Budget Flags",1)
W(wf,1,1,"BUDGET FLAGS – Base scope (median cost base, markup on materials only) vs Phoenixx's anchors").font=Font(bold=True,size=13)
FH=["Budget group","Anchor ZAR","Base median","Base @ +15%","Base @ +20%","Variance @ 20% (anchor − cost)","Status @ 15%","Status @ 20%","Base+Conditional @ 20%","Status Base+Cond @ 20%"]
hdr(wf,3,FH); r=4
for lab,phs,tgt in TARGETS:
    W(wf,r,1,lab); W(wf,r,2,tgt if tgt else "— (no anchor)")
    W(wf,r,3,"="+"+".join(f"Summary!B{prow[p]}" for p in phs))
    W(wf,r,4,"="+"+".join(f"Summary!D{prow[p]}" for p in phs))
    W(wf,r,5,"="+"+".join(f"Summary!F{prow[p]}" for p in phs))
    W(wf,r,9,"="+"+".join(f"(Summary!F{prow[p]}+Summary!H{prow[p]})" for p in phs))
    if tgt:
        W(wf,r,6,f"=B{r}-E{r}"); W(wf,r,7,f'=IF(D{r}<=B{r},"WITHIN","OVER")'); W(wf,r,8,f'=IF(E{r}<=B{r},"WITHIN","OVER")'); W(wf,r,10,f'=IF(I{r}<=B{r},"WITHIN","OVER")')
    for c in (2,3,4,5,6,9): wf.cell(row=r,column=c).number_format='#,##0'
    r+=1
W(wf,r,1,"Maintenance Package – Essential / Standard / Complete (no anchor)")
W(wf,r,3,f"='Maintenance Package'!E{mprefs['Essential']}"); W(wf,r,4,f"='Maintenance Package'!F{mprefs['Essential']}"); W(wf,r,5,f"='Maintenance Package'!H{mprefs['Essential']}")
W(wf,r,7,f"Standard R{mcalc['Standard']:,.0f} → R{mcalc['Standard']*1.2:,.0f} @20%; Complete R{mcalc['Complete']:,.0f} → R{mcalc['Complete']*1.2:,.0f} @20% (courier extra)")
for c in (3,4,5): wf.cell(row=r,column=c).number_format='#,##0'
r+=2
LEV=["RAINWATER (Phases 1–4) is OVER its R100,000 anchor even before markup. Largest lines and savings levers (base median, before markup):",
"• 4 × JoJo 5,250 L @ R5,999 median = R23,996 (+R3,000 delivery). Drop to 3 tanks (15.75 kL): −R6,454 incl. connector kit. Cheapest listing iLoveZA R4,999 (vs median) saves a further ~R1,000/tank if delivery to Plett works.",
"• Terraforce L22 × 400 (20 m² face) = R14,592 + cement/stone/mesh ≈ R34k Phase 2. Halving wall face to 10 m² saves ~R10–12k; site rock gabions avoid block cost entirely.",
"• 110 mm Class 6 pipe × 19 @ R379 = R7,201. Use SABS 100 kPa UG pipe (median R219) for buried gravity lines: −R3,040.",
"• Subsoil stone 8 m³ + infill 4 m³ @ R650/m³ = R7,800; screened site spoil for block infill: −R2,600.",
"• ESTIMATES in Phases 1–4 total R19,150 (compactor hire, rubble removal, formwork, pits, headwall, delivery) – firm local quotes may move these either way.",
"• To land ≤R100,000 at +20% the Phase 1–4 base must be ≈R84k; at +15% ≈R87.5k (services unmarked)."]
for t in LEV+["",
"Status rule: OVER if marked-up cost > anchor. Labour, contingency and delivery are not in these figures – the anchors must also cover labour."]:
    W(wf,r,1,t); r+=1
for i,w in enumerate([50,14,14,14,14,18,12,12,18,16],1): wf.column_dimensions[get_column_letter(i)].width=w
# Price points
wp=wb.create_sheet("Price Points")
hdr(wp,1,["Phase","Component","Supplier","Price ZAR incl VAT","Source type","URL","Note","Date checked"])
for i,x in enumerate(ptsrows,2):
    for j,v in enumerate(x,1): W(wp,i,j,v)
    wp.cell(row=i,column=4).number_format='#,##0.00'
for i,w in enumerate([18,40,40,14,30,80,40,12],1): wp.column_dimensions[get_column_letter(i)].width=w
wp.auto_filter.ref=f"A1:H{len(ptsrows)+1}"
# Suppliers
SH2=["Supplier","Website","Product categories","Local availability (Plett/Knysna/George)","Distribution channels","Retail outlets","Contact","Delivery to Plett / notes","Price capture status"]
wsu=wb.create_sheet("Suppliers"); hdr(wsu,1,SH2)
for i,row in enumerate(suppliers.S,2):
    for j,v in enumerate(row,1): W(wsu,i,j,v).alignment=Alignment(wrap_text=True,vertical="top")
for i,w in enumerate([34,32,40,36,24,26,30,40,30],1): wsu.column_dimensions[get_column_letter(i)].width=w
with open(OUT+"suppliers_database.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(SH2); w.writerows(suppliers.S)
json.dump([dict(zip(SH2,r)) for r in suppliers.S],open(OUT+"suppliers_database.json","w"),indent=1,ensure_ascii=False)
# Docs index
DH=["Supplier","Title","Type","Source URL","Local path / status","Bytes"]
docs=[l.rstrip("\n").split("\t") for l in open("dl_result.tsv")]
wd=wb.create_sheet("Supplier Docs"); hdr(wd,1,DH)
for i,row in enumerate(docs,2):
    for j,v in enumerate(row,1): W(wd,i,j,int(v) if j==6 and v.isdigit() else v)
for i,w in enumerate([24,50,12,80,70,12],1): wd.column_dimensions[get_column_letter(i)].width=w
with open(OUT+"supplier_docs/index.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(DH); w.writerows(docs)
# Tanks & Pipe + Compliance from earlier builder
src=open('/workspace/build_inv.py').read()
pre=src[:src.index('P={}')]; seg=src[src.index('# Tanks & pipe comparison'):src.index('wb.save')]
g=dict(); exec(pre,g); g.update(wb=wb,hf=hf,hfill=hfill); exec(seg,g)
wt=wb["Tanks & Pipe"]; wt.cell(row=wt.max_row+2,column=1,value="Note: STEP Building Supplies domain flagged unreliable by Spec Scraper (now serves spam); Chamberlain R5,699 promo ended 1 Nov 2026. Tank/pipe comparison carried from first pass (2026-11-01).")
wb.move_sheet("Tanks & Pipe",offset=len(wb.sheetnames)); wb.move_sheet("Compliance",offset=len(wb.sheetnames))
wb.save(OUT+"components_inventory.xlsx")
json.dump(dict(calc=calc,mcalc=mcalc,targets=TARGETS,npts=len(ptsrows),nsup=len(suppliers.S),ndocs=len(docs)),open("calc.json","w"),indent=1)
print("saved",len(ptsrows))

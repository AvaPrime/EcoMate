from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
D="2026-11-01"
FP="Found – page fetched"; FS="Found – search listing"; E="ESTIMATE – not found online"
B,C,A="Base","Conditional","Alternative (qty 0 = not counted)"
# (component, spec, supplier, url, unit, unit_price, qty, status, scope, notes)
P={}
P["1 Site Prep"]=("SITE PREP & EARTHWORKS (manual only)",None,[
("Survey pegs, builder's line, spray paint","Timber pegs x50, 100 m line, marker paint","Any hardware (Buco Plett / Build It)","",  "lot",350,1,E,B,"Basis: typical hardware pricing; no single listing found."),
("Pick head 2.8 kg","Imported pick head","Cashbuild","https://www.cashbuild.co.za/928-pick-hoe","ea",259.95,2,FS,B,"Lasher 3 kg R409.95 same page."),
("Pick handle","Hardwood handle","Cashbuild","https://www.cashbuild.co.za/928-pick-hoe","ea",84.95,2,FS,B,"Handles R84.95–R202.95."),
("Wheelbarrow 85 L","Economy steel","Cashbuild (leaflet)","https://www.cashbuild.co.za/module/gb_leaflet/download?id_leaflet=8065","ea",544.95,2,FS,B,"Bester 85 L ~R1,499 elsewhere (heavier duty)."),
("Shovels / spades / mattock","Round-nose shovel, spade, mattock","Any hardware","","ea",280,4,E,B,"Basis: typical retail R200–R350 each."),
("Selective clearing tools","Pruning saw, loppers, bow saw","Any hardware","","lot",650,1,E,B,"Protect W/N aloe & tree planting; no machine clearing."),
("Steel hand tamper","~200x200 mm plate, steel handle","Any hardware","","ea",450,2,E,B,"Basis: typical R350–R550. No listing found."),
("Plate compactor hire (hand-guided, 90 kg)","Petrol vibratory plate, ~4 days","Local hire (Plett/Knysna)","","day",450,4,E,B,"Not heavy machinery but is small plant – confirm acceptable. Buy option: R10,766 (Turner Morris, Epacon) https://epacon.co.za/product-category/construction-machinery/compactors/plate-compactors-2/"),
("Plate compactor – buy (alternative)","90 kg petrol plate","Epacon (Turner Morris)","https://epacon.co.za/product-category/construction-machinery/compactors/plate-compactors-2/","ea",10766,0,FS,A,"Only if hire unavailable; resale value."),
("Geotextile Bidim A2 1.3 m x 150 m","Non-woven, wall backing + drain wrap","Bidim Masters","https://bidimmasters.co.za/store/","roll",2594,1,FS,B,"Covers phases 1–3 wrap needs; 1.8 m roll R3,591."),
("Rubble/green waste removal","Skip / bakkie loads","Local","","lot",2500,1,E,B,"Basis: Garden Route skip ~R2,000–R3,000."),
])
P["2 Plinths & Walls"]=("PLINTHS, TIERED PLATFORMS & RETAINING WALLS",None,[
("Cement PPC Surebuild 42.5N 50 kg","Plinth concrete (~3.5 m³ @ 7 bags/m³) + block infill mortar","BUCO (has Plett branch)","https://www.buco.co.za/departments/building-materials/cement/ppc-surebuild-cement-42-5n-50kg-1016533","bag",129.97,30,FS,B,"Cheaper: R89.60 SA Home Builder Store (Gauteng) – delivery to Plett will erase saving."),
("River/plaster sand","Concrete sand, delivered Plett","Moot Sand en Klip","https://mootsandklip.co.za/product-category/online-shop/sand-and-stone/","m³",620,3,FS,B,"Listed R550–R620/m³ incl. VAT; used upper. DenRon Plett 044 533 0884 for local quote."),
("19 mm concrete stone","Delivered Plett","Moot Sand en Klip","https://mootsandklip.co.za/product-category/online-shop/sand-and-stone/","m³",650,3,FS,B,"Listed R590–R650/m³; used upper."),
("Reinforcing mesh Ref 193","2.4 m x 6 m sheet","Cashbuild","https://www.cashbuild.co.za/reinforcing-mesh/306526-welded-mesh-r-19324-m-x-6-m","sheet",432.95,3,FS,B,"Non-SABS; SABS versions R559–R648."),
("Rebar Y12 x 6 m","Edge/thickening bars","Cashbuild","https://www.cashbuild.co.za/steel-sections/476005-reinforcing-rod-y12mm-x-6m-450-mpa","bar",109.95,12,FS,B,""),
("Formwork timber + pegs","38x152 boards, reusable, nails","Local timber (Plett Timbers / Buco)","https://pletttimbers.co.za/","lot",3000,1,E,B,"Basis: ~60 m board @ R45–R55/m. No online price found."),
("Plastic DPM under slabs","250 micron, ~35 m²","Any hardware","","roll",650,1,E,B,"Basis: typical 30 m² roll price."),
("Terraforce L22 retaining block","300x230x200 mm; ~20 m² wall face (20 m x ~1 m avg) @ ~20 blocks/m²","Builders (out of stock online)","https://www.builders.co.za/Building-Materials/Bricks/Plaster-Bricks/Terraforce-L22-Retaining-Block-300-x-230-x-200-mm/p/000000000000473462","ea",35,400,FS,B,"Only published unit price found; blocks/m² to verify with Terraforce/ local licensee (Plett/George). Wall >1.5 m needs engineer."),
("Cap / coping blocks","Coping for 20 m wall","Local precaster","","m",120,20,E,B,"Basis: estimate; no Terraforce cap price online."),
("Crushed stone / soil infill for blocks","Block cell fill","Moot Sand en Klip","https://mootsandklip.co.za/product-category/online-shop/sand-and-stone/","m³",650,4,FS,B,"Can use screened site spoil to cut cost."),
("Biaxial geogrid TGSG4040 3.8 x 30 m","Only if wall >1.2–1.5 m or surcharge","Geosynthetics Africa","https://geosynthetics.co.za/product/tensar-biaxial-tgsg4040-geogrids-prices/","roll",6000,1,FS,C,"Inframat R7,500. Gravity Terraforce walls under ~1.2 m usually need none – engineer to confirm."),
("ALT: Gabion basket 2x1x1 m galvanised","Woven mesh","Pavement Materials Group","https://www.pavementmaterials.co.za/products/hexagonal-woven-mesh-gabion-baskets-2m-x-1m-x-1m","ea",1200,0,FS,A,"10 baskets for 20 m x 1 m wall. Only cheap if site rock used for fill."),
("ALT: Gabion rock 80–300 mm","Bought rock, ~2 t/m³","Builders Merchant (Cape Town)","https://www.buildersmerchant.co.za/products/100-250mm-selected-gabion-rock-8-ton-grey","m³",2925,0,FS,A,"R5,850 / 8 t = ~R2,925/m³; 20 m³ needed = ~R58,500 → gabions more expensive than Terraforce unless site stone."),
("ALT: Treated pine sleepers H4 200x100x2.4 m","Low (<0.8 m) terraces only","Plett Timbers (quote)","https://pletttimbers.co.za/","ea",280,0,E,A,"No SA online sleeper price found; basis R220–R320. 15–20-yr life; cheapest for low steps."),
("ALT: Dry-stone wall (site stone)","Labour-only if site rock available","—","","m²",0,0,E,A,"Zero material cost; slow; height limit ~1 m on this slope."),
])
P["3 Subsoil Drainage"]=("SUBSOIL DRAINAGE",None,[
("110 mm slotted HDPE drain pipe, 6 m","Behind walls + platform perimeters (~50 m)","Inframat","https://www.inframat.co.za/collections/geopipes","length",300,9,FS,B,"R270–R300/6 m; slotted uPVC equivalent. Sock-fitted pipe (Geosynthetics Africa) on quote."),
("Geotextile sock / wrap","Use Bidim A2 roll from Phase 1","(Phase 1)","","—",0,0,E,B,"Already covered by Phase 1 Bidim roll."),
("19 mm free-draining stone","Trench 0.3 x 0.5 m x 50 m ≈ 7.5 m³","Moot Sand en Klip","https://mootsandklip.co.za/product-category/online-shop/sand-and-stone/","m³",650,8,FS,B,""),
("Collection / inspection pits","Brick/precast 450 mm pits with grid","Local","","ea",1200,2,E,B,"Basis: bricks+cement+grid cover materials."),
("Outlet headwall","Small mass-concrete headwall at discharge","Local (uses Phase 2 materials)","","ea",1500,1,E,B,"Must NOT discharge directly into eastern servitude gully without energy dissipation."),
("110 mm flap valve / non-return outlet","PVC flap at headwall","Plumbing merchant","","ea",650,1,E,B,"No SA online listing found."),
("110 mm 45° bends / Y-junctions (UG)","Drain fittings","Cashbuild","https://www.cashbuild.co.za/pvc-underground-fittings/552203-underground-bend-110mm-x-45-deg-plain-sabs","ea",97.95,6,FS,B,"Bends listed R40.83–R97.95; used upper."),
("Riprap / dump rock at outlet","~1 m³ energy dissipator","Builders Merchant","https://www.buildersmerchant.co.za/products/100-250mm-selected-gabion-rock-8-ton-grey","m³",2925,1,FS,B,"Use site rock if available."),
])
P["4 Roof & Rainwater"]=("ROOF COLLECTION, RAINWATER PIPING & STORAGE",None,[
("PVC D-shape gutter 125 mm x 4 m","~50 m total gutter (166+58+51 m² roofs)","Toolhome (SouthPro)","https://toolhome.co.za/products/pvc-gutter-d-shape-40m","length",239,13,FS,B,"Builders from R241.73 sale. Measure actual eaves length."),
("Gutter fascia brackets","@ ~0.8 m spacing","Brights / Builders (range)","https://www.brights.co.za/plumbing-bathroom-accessories/plumbing/guttering","ea",16.95,65,FS,B,"Listed R11.99–R16.95; used upper."),
("Gutter outlet 125 mm","Drop outlets","Build It DTM","https://builditdtm.co.za/product/pvc-gutter-outlet-80mm-drop-125mm-vynadp/","ea",64.95,8,FS,B,"Range R39.90–R64.95; used upper. NB 80 mm drop – for 110 mm downpipes use 110 adaptor."),
("Gutter stop ends","PVC","Builders (search listing)","https://www.agrimark.co.za/category/bathroom-kitchen-plumbing/plumbing/gutter-pipes-fittings","ea",15.90,8,FS,B,"Some retailers list R355 – verify."),
("Gutter corners/angles","Internal/external","Any","","ea",120,6,E,B,"Basis: estimate."),
("Aluminium gutter leaf mesh 125 mm","~50 m","Gutter Guard SA","https://www.gutterguard.co.za/products/gutter-guard-product-range/","m",57.50,50,FS,B,"R50/m ex VAT → R57.50 incl. Cheaper roll R44/6 m (raines.africa)."),
("First-flush diverter 110 mm","One per collection line","Gutter Guard SA","https://gutterguard.co.za/products/first-flush-systems/","ea",395,4,FS,B,"RotoTank R320; chamber pipe extra."),
("110 mm uPVC Class 6 pipe x 6 m","Downpipes (~32 m) + gravity collection (~80 m)","SID Manufacturing","https://www.sidmanufacturing.co.za/shop/category/pvc-products-upvc-pipes-upvc-class-6-469","length",400.50,19,FS,B,"CHEAPER: SABS 110 mm UG drainage pipe R219 (K.Carrim) for gravity lines – see alt row."),
("ALT: 110 mm UG drainage pipe 6 m (SABS)","For buried gravity rain lines","K.Carrim","https://carrimonline.co.za/product/pvc-110mm-underground-pipe-6m-100kpa-sabs/","length",219,0,FS,A,"Saves ~R2,500 on 14 lengths; acceptable for non-pressure gravity rainwater."),
("110 mm bends 45°","Fittings","Cashbuild","https://www.cashbuild.co.za/pvc-underground-fittings/552203-underground-bend-110mm-x-45-deg-plain-sabs","ea",97.95,20,FS,B,""),
("110 mm Y-junctions","Fittings","Global Hardware","https://online.globalhardware.co.za/product/110mm-x-45-pvc-ug-y-junction/","ea",130,8,FS,B,"Range R95–R130; used upper."),
("Solvent cement + cleaner","1 L tins","Any","","set",350,2,E,B,"Basis: estimate."),
("JoJo 5,250 L vertical tank (green)","4 tanks = 21 kL; ~1.8 m dia, ~100 kg – hand-carriable by 4–6 people","Mr Kok","https://www.mrkokonline.com/products/jojo-tanks/","ea",6222,4,FP,B,"Chamberlain special R5,699 (to 1 Nov 2026); 4×5,250 is cheaper/L than 2×10 kL and easier to hand-place on slope."),
("Tank outlet/overflow fitting kit","Tank connector, ball valve, mozzie screen","Leroy Merlin (JoJo kit, 2025 promo)","https://www.cataloguespecials.co.za/specials/jojo/leroy-merlin","ea",400,4,E,B,"Last seen R369 (May–Jun 2025 promo); estimate R400 current."),
("50 mm overflow pipe (uPVC Class 9 6 m)","Overflows to subsoil/attenuation, not gully","SID Manufacturing","https://www.sidmanufacturing.co.za/shop/category/pvc-products-upvc-pipes-466","length",150.08,4,FS,B,""),
("Tank delivery to Plett","Gauteng-priced tanks – transport","Supplier quote","","lot",3000,1,E,B,"Get local Plett/Knysna JoJo dealer price vs Gauteng+transport."),
("ALT: JoJo 10,000 L vertical","2 tanks instead of 4×5,250","Mr Kok","https://www.mrkokonline.com/products/jojo-tanks/","ea",14817,0,FP,A,"~180 kg, 2.2 m dia x 3.1 m – awkward to hand-place on slope."),
("ALT: AquaTanks 10,000 L vertical","8-yr warranty","Aqua Tanks","https://aqua-tanks.co.za/shop/vertical-tanks/aquatanks-vertical-water-tank-10000l/","ea",15999,0,FS,A,""),
("ALT: Galvanised tank stand 5,000 L, 1.5 m","Only if elevation needed","STEP Building Supplies","https://www.stepbuildingsupplies.co.za/collections/tank-stands","ea",10378,0,FS,A,"Not needed – slope provides head; use concrete plinths (Phase 2)."),
])
P["5 Borehole"]=("BOREHOLE SUPPLY & PUMPING",None,[
("4\" borehole pump kit 0.75 kW (DAB Waterpack)","Pump+motor+cable+control; size after yield/depth test","Zisabo","https://www.zisabo.co.za/products/dab-waterpack-4-inch-borehole-pump-kit","kit",6528,1,FS,B,"Hurricane 0.75 kW combo R4,950 ex VAT (borehole-pumps.co.za)."),
("ALT: Grundfos SQ 3-65 1.15 kW","Soft-start, dry-run protection","OneShop / Takealot","https://oneshop.co.za/products/submersible-groundwater-pumps-sq-3-65-115kw-200-240v-50-60hz-1917-c24cd94c/645616","ea",17950,0,FS,A,"Mainline R19,035. Premium; best for long life/low-yield boreholes."),
("ALT: Pedrollo 4SRm 0.75 kW","—","Pedropumps (quote only)","https://www.pedropumps.com/borehole-pumps/","ea",0,0,E,A,"No price published – quote required."),
("HDPE 50 mm PN10 PE100 – 100 m roll","Drop pipe + buried run to tanks","Hurricane Pumps","https://hurricanepumps.co.za/product/hdpp05010-100-hdpe-pipe-50mm-class-10-100m/","roll",2357.50,1,FS,B,"R2,050 ex VAT. SID R2,479.69; AfriPumps R2,834."),
("ALT: LDPE 50 mm Class 6 – 100 m","—","SID Manufacturing","https://www.sidmanufacturing.co.za/shop/category/low-pressure-products-ldpe-pipes-ldpe-class-6-399","roll",3565.74,0,FS,A,"MORE expensive than HDPE at 50 mm and only 6 bar – NOT suitable as rising main."),
("ALT: uPVC 50 mm Class 9 x 6 m","Buried horizontal run only","SID Manufacturing","https://www.sidmanufacturing.co.za/shop/category/pvc-products-upvc-pipes-466","length",150.08,0,FS,A,"~R25/m vs HDPE ~R24/m – no saving; brittle, not for drop pipe."),
("HDPE compression fittings 50 mm","Couplers, elbows, adaptors","Irrigation merchant","","lot",1200,1,E,B,"Basis: ~6 fittings @ R150–R250."),
("Borehole headworks","Stainless/galv. 50 mm wellhead + sanitary seal + cable gland","Pump merchant","","set",1800,1,E,B,"No SA headworks listing found; 316 SS 50 mm cap R35 (TMB) only."),
("24 L pressure tank","Horizontal steel","Water Pumps Pretoria","https://waterpumpspretoria.co.za/product/horizontal-24l-pressure-steel-tank/","ea",860,1,FS,C,"Only needed if borehole pumps direct to pressure line. If it fills a tank via float, omit."),
("Brass ball valve 50 mm full bore","Isolation","Toolhome (Torrenti)","https://toolhome.co.za/products/torrenti-full-50mm-bore-ball-type-valve-blue","ea",579,2,FS,B,""),
("Brass swing check valve 50 mm","NRV","A&J Plastics","https://ajplastics.co.za/products/valve-swing-check-brass-50mm","ea",510,2,FS,B,"Toolhome R589."),
("Float switch / tank-full cut-off","Cable float","Pump merchant","","ea",450,1,E,B,"Basis: typical R350–R550."),
])
P["6 Header Tank"]=("HEADER TANK & DISTRIBUTION",None,[
("JoJo 5,250 L vertical (header)","On concrete plinth at site high point (~57 m)","Mr Kok","https://www.mrkokonline.com/products/jojo-tanks/","ea",6222,1,FP,B,"Plinth in Phase 2. No stand/cradle needed given 10–12 m fall."),
("ALT: Tank stand 5,000 L, 1.5 m galv.","Only if no high ground available","STEP","https://www.stepbuildingsupplies.co.za/collections/tank-stands","ea",10378,0,FS,A,""),
("Transfer pump rain-tanks → header","DAB Jetcom 102M 0.75 kW + DSK controller","DIY Direct SA","https://www.diydirectsa.co.za/product/dab-jetcom-102m-auto-0-75kw-230v-with-dsk-controller/","ea",3699,1,FS,B,"Budget: Jordan 0.75 kW + controller R1,850."),
("Inlet kit","25 mm brass float valve + tank connector","Plumbing merchant","","set",450,1,E,B,"Basis: estimate."),
("50 mm outlet manifold – ball valves","Brass 50 mm","Toolhome","https://toolhome.co.za/products/torrenti-full-50mm-bore-ball-type-valve-blue","ea",579,3,FS,B,""),
("50 mm uPVC Class 9 x 6 m","Manifold & distribution","SID Manufacturing","https://www.sidmanufacturing.co.za/shop/category/pvc-products-upvc-pipes-466","length",150.08,4,FS,B,""),
("Manifold fittings","Tees, adaptors, unions","Plumbing merchant","","lot",800,1,E,B,"Basis: estimate."),
("UV steriliser 55 W, 1\" ports, 45 L/min","Point-of-entry disinfection","The Water Filter Factory","https://thewaterfilterfactory.co.za/products/4-pin-uv-sterilizer-55w-45l-min-1-inch-ports","ea",2195,1,FS,B,"40 W Wonder HC-720 (¾\") R4,159 at H2O Warehouse. Needs 5 µm prefilter (Phase 7)."),
("Isolation valves 25 mm","Brass","Plumbing merchant","","ea",180,4,E,B,"Basis: estimate."),
])
P["7 Water Treatment"]=("WATER TREATMENT",None,[
("Big Blue 20\" housing, 1\" ports","3 stages: 20 µm / 5 µm / carbon","Kamano","https://kamanoindustrial.co.za/product/big-blue-20-inch-single-filter-housing/","ea",630,3,FP,B,"Delivery R550 from Polokwane."),
("20\" BB sediment cartridge 5 µm","Spun PP, + spares","Osmotech","https://www.osmotech.co.za/product-category/20inch-big-blue-replacement-filter-cartridges/","ea",169.50,4,FS,B,"6-pack R957.50; H2O Warehouse eco R151."),
("20\" BB carbon block cartridge","+1 spare","Kamano","https://kamanoindustrial.co.za/product/20-inch-carbon-block-filter-cartridge-big-blue/","ea",198,2,FS,B,""),
("Wall frame / brackets, gauges, unions","For 3 housings","Merchant","","lot",900,1,E,B,"Basis: estimate."),
("Lockable enclosure – steel shed 1.5 x 0.9 m","Galvanised, lockable","Savvy Sheds","https://savvysheds.co.za/products/outdoor-metal-storage-shed-with-slope-roof-1-5m-x-0-9m-5ft-x-3ft","ea",6999,1,FS,B,"Or a brick/block kiosk using Phase 2 materials."),
("Brackish RO 250 L/h, 1x4040 BWRO membrane","For borehole TDS ≈3,900 mg/L","Water Company","https://watercompany.co.za/product/250-lph-ro-system-1-x-4040-membrane/","ea",28273.84,1,FS,C,"Range R28k–R69k (FernAqua R36,500; H2O Warehouse R41,650). VAT/shipping to confirm."),
("Antiscalant dosing + pre-RO filtration","Dosing pump + chemical","RO supplier","","set",3500,1,E,C,"Basis: estimate; mandatory for brackish RO."),
("RO permeate storage JoJo 2,700 L","Treated-water buffer","Plumblink","https://www.plumblink.co.za/product/jojo-water-tank-vertical-2700l-green","ea",4848.11,1,FS,C,"Move.store R3,542."),
("RO brine disposal","Evaporation/soak or sewer – NOT servitude","—","","lot",5000,1,E,C,"~40–50% of feed becomes brine. Must comply with Bitou by-laws; cannot discharge to stormwater/gully."),
("Ozone generator kit 4 g/h (tank)","Iron/Mn oxidation, disinfection","Eco-Tec","https://eco3.co.za/Ozonizer_specials.htm","ea",11494.25,1,FS,C,"R9,995 ex VAT. Optional – UV + carbon covers rainwater disinfection."),
("ALT: Domestic RO 400 GPD (undersink-type)","Aqua Care","Puritech","https://puritech.co.za/product/aqua-care-400gpd-domestic-ro-system/","ea",3450,0,FS,A,"NOT suitable for ~3,900 mg/L feed – fine only for drinking-tap polishing of rainwater."),
("ALT: Ion-exchange softener 25 L (Runxin F63C3)","Auto-regenerating","FilterShop","https://www.filtershop.co.za/bronze-series-25-litre-water-softener","ea",13000,0,FS,A,"NOT RECOMMENDED: does not lower TDS, adds sodium (worsens SAR). FernAqua R8,150–R19,150."),
])
P["8 Irrigation"]=("IRRIGATION (sub-surface drip)",None,[
("16 mm PC dripline 2.4 L/h @ 330 mm, 100 m","~600 m for ~250 m² beds/lawn","Aquamart (Toro)","https://www.aquamart.co.za/product/toro-landscape-drip-pc-16mm2-4l-h33cm-spacing-100m/","roll",1180,6,FS,B,"For SDI prefer anti-siphon PC line (Afriq 400–1,000 m rolls R3,108–R6,500, iunlimited.co.za)."),
("Hunter PGV 25 mm 24 VAC solenoid","Jar-top, no flow control","SuperPump Shop","https://www.superpump.co.za/shop/product/hunter-pgv-25mm-jar-top-n-f-valve/","ea",361.04,4,FS,B,""),
("Hunter X2 4-station controller","Wi-Fi compatible (WAND extra)","A&J Plastics","https://ajplastics.co.za/products/hunter-x2-4-station-wi-fi-compatible-controller","ea",2117.15,1,FS,B,"Furnivo R2,074.20."),
("Hunter Rain-Clik rain sensor","","Aquamart","https://www.aquamart.co.za/product-category/irrigation/controllers/","ea",847,1,FS,B,""),
("Disc filter 25 mm 130 µm (Azud)","","Waterware","https://waterware.co.za/product/azud-disc-mod100-25mm-red-130mic/","ea",209,1,FS,B,""),
("RPZ backflow preventer 25 mm brass","","Aqua Aero Vitae","https://a2v.co.za/product/25mm-brass-rpz-backflow-prevention-valve/","ea",6354,1,FS,C,"Only required if irrigation can connect to municipal supply. Tank/borehole-only with air gap → omit (saves R6,354)."),
("Manifold, PVC/LDPE 25–32 mm + fittings","Valve manifold","Irrigation merchant","","lot",1500,1,E,B,"Basis: estimate."),
("Valve boxes","Standard/jumbo","Irrigation merchant","","ea",250,2,E,B,"Basis: estimate."),
("Dripline fittings, stakes, flush & air-release valves","","Irrigation merchant","","lot",1400,1,E,B,"Basis: estimate."),
("Multicore 24 V irrigation cable","~50 m","Irrigation merchant","","lot",900,1,E,B,"Basis: estimate."),
("Supply line 32 mm HDPE/LDPE","~50 m","Irrigation merchant","","lot",1200,1,E,B,"Basis: ~R20–R25/m."),
])
P["9 Fire Suppression"]=("FIRE SUPPRESSION – basic domestic wildfire point",None,[
("Fire reserve tank JoJo 5,250 L","Dedicated reserve; ~35–50 min at 100–150 L/min","Mr Kok","https://www.mrkokonline.com/products/jojo-tanks/","ea",6222,1,FP,B,"Zero-cost option: reserve bottom ~5 kL of rain tanks by raising domestic draw-off."),
("Petrol high-pressure pump 6.5 hp","Works during power cuts/fire","Rylo Group","https://rylogroup.co.za/product/6-5hp-petrol-high-pressure-pump/","ea",4455,1,FS,B,"Hoffmann HP150D two-stage R17,672 (SuperPump) for higher pressure."),
("Fire hose reel 30 m x 19 mm, SABS, complete","SANS 543","Diamond Fire Service","https://diamondfireservice.co.za/product/fire-hose-reel-with-stopcock-pvc-nozzle-complete-sabs-30m/","ea",2250,2,FS,B,"Ammo R1,140."),
("38 mm PVC layflat hose 20 m","Supply/attack line from pump","Lekr","https://lekr.co.za/shop/blue-pvc-layflat-hose-38-10mm-x-20-metre-roll/","roll",609,2,FS,B,"Not certified fire hose – SANS 1086 hose on quote."),
("Couplings + branch nozzle","38 mm","Fire supplier","","set",800,1,E,B,"Basis: estimate."),
("Pump-to-reel piping 25/32 mm HDPE + valves","","Merchant","","lot",1500,1,E,B,"Basis: estimate."),
("9 kg DCP extinguisher SANS 1910","House + pump shed","Tactical Distributors","https://www.tacticaldistributors.co.za/product/dcp-fire-extinguisher-9kg/","ea",595,2,FS,B,""),
("WASP wildfire roof/gutter sprinkler kit","2 sprinklers, hoses, mounts","Vulcan Risk Solutions","https://vulcanrisksolutions-store.com/products/wasp-home-wildfire-protection-kit","kit",1870,1,FS,B,""),
("PPE","Goggles, leather gloves, cotton overalls, fire beater","Safety supplier","","set",1500,1,E,B,"Basis: estimate."),
("ALT: Permanent roof/property saturation system","Engineered","Vulcan Risk Solutions","https://vulcanrisksolutions.com/vulcan-wildfire/property-defence-systems/","system",50000,0,FS,A,"'From R50,000' – this is the R60k-tier option."),
])
P["10 Electrical"]=("ELECTRICAL",None,[
("Surfix 2.5 mm² 2C+E, 100 m","Pump/power circuits in conduit","K.Carrim","https://carrimonline.co.za/product/surfix-flat-2-5mm-100m-2ce/","roll",2199,1,FS,B,"Surfix is NOT for direct burial – use in conduit or SWA."),
("Surfix 1.5 mm² 2C+E, 100 m","Controls/lighting","Cashbuild","https://www.cashbuild.co.za/859-surfix-flat","roll",1659.95,1,FS,B,""),
("SWA armoured cable 2.5 mm² 3-core","Buried runs to borehole/tanks (~60 m)","Electrical wholesaler","","m",48,60,E,B,"Basis: typical R40–R55/m; not priced online this session."),
("Earth leakage 63 A 2P 30 mA","RCD","Full Circle Solar","https://www.fullcirclesolar.co.za/product/earth-leakage-din-2p-30ma-63a-vat-incl/","ea",368,1,FS,B,""),
("Type 2 SPD 2P 20 kA (Citel)","Surge protection","(search listing)","https://keyelectric.co.za/","ea",427.39,1,FS,B,"Range R236–R1,438; verify exact listing URL."),
("IP65 lockable isolator 20 A 2P","At each pump","Key Electric","https://keyelectric.co.za/shop/encl-isolator-20a-2p-ip65-lockable/","ea",138.25,4,FS,B,"R120.22 ex VAT."),
("PVC conduit 20 mm x 4 m","","Livecopper","https://www.livecopper.co.za/collections/conduit-accessories","length",29,20,FS,B,""),
("Outdoor IP65 DB + MCBs","4–8 way","Electrical wholesaler","","set",1100,1,E,B,"Basis: estimate."),
("Electrician installation + COC","SANS 10142-1 COC","Registered electrician","","lot",3500,1,E,B,"Basis: estimate; COC legally required."),
])
P["11 Monitoring"]=("MONITORING & COMMISSIONING",None,[
("Water meter 25 mm brass","Borehole + municipal/irrigation","GeeWiz / Tighten Up (range)","https://www.geewiz.co.za/irrigation-fittings/251320-water-meter-25mm-piston-type-brass.html","ea",2783,2,FS,B,"Range R1,667–R2,783; used upper."),
("Wi-Fi ultrasonic tank level monitor","Rain store + header","Leroy Merlin","https://leroymerlin.co.za/wireless-wifi-ultrasonic-water-level-monitor","ea",1650,2,FS,B,"R1,100–R1,650 across sellers; used upper."),
("GSM/cellular level sensor","If no Wi-Fi at tanks","Augos","https://shop.augos.co.za/products/water-level-sensor-1","ea",5925,1,FS,C,"+R150/month. JoJo Sigfox monitor R3,999."),
("5-in-1 pH/TDS/EC/salinity tester","","Takealot (via Buck.cheap)","https://buck.cheap/product/85510c34-46e6-4a26-934c-98770e101e56","ea",455,1,FS,B,""),
("Lab retest SANS 241 (Bemlab)","Post-treatment verification","Bemlab","","test",2500,1,E,B,"Basis: estimate; request quote."),
("Plumbing COC (PIRB plumber)","","Registered plumber","","lot",1500,1,E,B,"Basis: estimate."),
("As-built drawings & O&M manual","","Designer","","lot",3000,1,E,B,"Basis: estimate; can be DIY."),
])
TARGETS=[("Rainwater harvesting (Phases 1–4)",["1 Site Prep","2 Plinths & Walls","3 Subsoil Drainage","4 Roof & Rainwater"],100000),
("Header tanks & distribution (Phases 5–6)",["5 Borehole","6 Header Tank"],40000),
("Water treatment (Phase 7)",["7 Water Treatment"],120000),
("Irrigation (Phase 8)",["8 Irrigation"],30000),
("Fire suppression (Phase 9)",["9 Fire Suppression"],60000),
("Electrical + Monitoring (Phases 10–11, no target set)",["10 Electrical","11 Monitoring"],None)]

wb=Workbook(); ws0=wb.active; ws0.title="Summary"
H=["#","Component","Specification","Supplier","URL","Unit","Unit price ZAR (incl VAT)","Qty","Line total ZAR","Price status","Scope","Date checked","Notes / alternatives"]
hf=Font(bold=True,color="FFFFFF"); hfill=PatternFill("solid",fgColor="1F4E78")
est=PatternFill("solid",fgColor="FFF2CC"); alt=PatternFill("solid",fgColor="EDEDED"); cond=PatternFill("solid",fgColor="DDEBF7")
widths=[5,38,40,26,45,8,14,7,14,26,16,12,60]
refs={}
for name,(title,_,rows) in P.items():
    ws=wb.create_sheet(name)
    ws["A1"]=f"Phase {name.split()[0]} – {title}"; ws["A1"].font=Font(bold=True,size=13)
    ws["A2"]="Prices incl. VAT unless noted; yellow = ESTIMATE (not found online); blue = Conditional; grey = Alternative (qty 0, not counted)."
    for i,h in enumerate(H,1):
        c=ws.cell(row=4,column=i,value=h); c.font=hf; c.fill=hfill; c.alignment=Alignment(wrap_text=True)
    r=5
    for n,row in enumerate(rows,1):
        comp,spec,sup,url,unit,price,qty,st,sc,notes=row
        vals=[n,comp,spec,sup,url,unit,price,qty,None,st,sc,D,notes]
        for i,v in enumerate(vals,1): ws.cell(row=r,column=i,value=v).alignment=Alignment(wrap_text=True,vertical="top")
        ws.cell(row=r,column=9,value=f"=G{r}*H{r}")
        ws.cell(row=r,column=7).number_format=ws.cell(row=r,column=9).number_format='#,##0.00'
        if url: ws.cell(row=r,column=5).hyperlink=url
        f = alt if sc==A else (est if st==E else (cond if sc==C else None))
        if f:
            for i in range(1,14): ws.cell(row=r,column=i).fill=f
        r+=1
    last=r-1; rng=lambda col:f"{col}5:{col}{last}"
    labels=[("Base subtotal",f'=SUMIFS({rng("I")},{rng("K")},"Base")'),
            ("  of which ESTIMATES",f'=SUMIFS({rng("I")},{rng("K")},"Base",{rng("J")},"{E}")'),
            ("Conditional items",f'=SUMIFS({rng("I")},{rng("K")},"Conditional")'),
            ("Base + Conditional",f"=I{r+1}+I{r+3}")]
    r+=1; refs[name]={}
    for lab,fm in labels:
        ws.cell(row=r,column=8,value=lab).font=Font(bold=True)
        c=ws.cell(row=r,column=9,value=fm); c.font=Font(bold=True); c.number_format='#,##0.00'
        refs[name][lab.strip()]=f"'{name}'!I{r}"; r+=1
    for i,w in enumerate(widths,1): ws.column_dimensions[get_column_letter(i)].width=w
    ws.freeze_panes="C5"

# Summary
ws=ws0
ws["A1"]="EcoMate Water Independence System – 30 Lismore Ave, Plettenberg Bay – Materials inventory (manual install, no crane)"; ws["A1"].font=Font(bold=True,size=13)
ws["A2"]=f"Prices checked {D} from SA online listings. Materials only – LABOUR, VAT-exempt fees, contingency and most delivery EXCLUDED. Original proposal R601,120."
hdr=["Phase","Base subtotal","of which estimates","Conditional","Base + Conditional"]
for i,h in enumerate(hdr,1):
    c=ws.cell(row=4,column=i,value=h); c.font=hf; c.fill=hfill
r=5; prow={}
for name in P:
    ws.cell(row=r,column=1,value=f"Phase {name}")
    for j,k in enumerate(["Base subtotal","of which ESTIMATES","Conditional items","Base + Conditional"],2):
        c=ws.cell(row=r,column=j,value="="+refs[name][k]); c.number_format='#,##0'
    prow[name]=r; r+=1
ws.cell(row=r,column=1,value="TOTAL (all phases)").font=Font(bold=True)
for j in range(2,6):
    L=get_column_letter(j); c=ws.cell(row=r,column=j,value=f"=SUM({L}5:{L}{r-1})"); c.font=Font(bold=True); c.number_format='#,##0'
tot=r; r+=3
h2=["Budget group","Target ZAR","Base subtotal","Base + Conditional","Variance vs target (Base+Cond)","Status"]
for i,h in enumerate(h2,1):
    c=ws.cell(row=r,column=i,value=h); c.font=hf; c.fill=hfill
r+=1
for lab,phs,tgt in TARGETS:
    ws.cell(row=r,column=1,value=lab)
    ws.cell(row=r,column=2,value=tgt if tgt else "—")
    ws.cell(row=r,column=3,value="="+"+".join(f"B{prow[p]}" for p in phs)).number_format='#,##0'
    ws.cell(row=r,column=4,value="="+"+".join(f"E{prow[p]}" for p in phs)).number_format='#,##0'
    if tgt:
        ws.cell(row=r,column=5,value=f"=B{r}-D{r}").number_format='#,##0'
        ws.cell(row=r,column=6,value=f'=IF(D{r}<=B{r},"Within target","OVER target")')
    ws.cell(row=r,column=2).number_format='#,##0'; r+=1
ws.cell(row=r,column=1,value="TOTAL vs targets").font=Font(bold=True)
ws.cell(row=r,column=2,value=f"=SUM(B{r-6}:B{r-1})").number_format='#,##0'
ws.cell(row=r,column=3,value=f"=SUM(C{r-6}:C{r-1})").number_format='#,##0'
ws.cell(row=r,column=4,value=f"=SUM(D{r-6}:D{r-1})").number_format='#,##0'
r+=2
notes=["KEY FLAGS:",
"1. 'Wastewater treatment ~R120k' in brief interpreted as WATER treatment (Phase 7). A real 6-person sewage package plant is ~R100k+ (quote-only: Biorock, Eco Tanks, Big Red) – clarify.",
"2. Borehole EC 595 mS/m ≈ 3,900 mg/L TDS (3.5× SANS 241 limit of 170 mS/m). Only brackish RO (4040 membrane) fixes this; domestic 400 GPD RO and softeners are unsuitable. Softener worsens SAR.",
"3. RO brine (40–50% of feed) cannot go to the eastern stormwater servitude – disposal route needed before committing to RO.",
"4. Targets for header tanks (R40k), irrigation (R30k) and treatment (R120k) look GENEROUS at materials level; labour is the real cost driver.",
"5. Fire: a basic wildfire point is ~R20–25k materials; R60k only buys a permanent roof-saturation system (Vulcan from R50k).",
"6. Retaining wall quantities (20 m² face) are assumptions – an engineer's layout may change Phase 2 a lot; walls >1.5 m need engineering.",
"7. Many cheapest prices are Gauteng retailers – add transport or price locally (BUCO Plett, Build It, Plett Timbers, DenRon, Moot Sand en Klip)."]
for t in notes:
    ws.cell(row=r,column=1,value=t); r+=1
for i,w in enumerate([55,16,16,16,22,16],1): ws.column_dimensions[get_column_letter(i)].width=w

# Tanks & pipe comparison
wt=wb.create_sheet("Tanks & Pipe",1)
wt["A1"]="Tank options (prices incl VAT, checked "+D+")"; wt["A1"].font=Font(bold=True,size=13)
th=["Tank","Size L","Supplier","Price ZAR","R per litre","Footprint / notes","URL","Status"]
for i,h in enumerate(th,1):
    c=wt.cell(row=2,column=i,value=h); c.font=hf; c.fill=hfill
tanks=[("JoJo vertical 2,700 L (was 2,500)",2700,"Move.store",3542,"Ø~1.44 m","https://move.store/products/jojo-tank-water-vertical-2700l",FS),
("JoJo vertical 2,700 L",2700,"Plumblink",4848.11,"H 1.86 m","https://www.plumblink.co.za/product/jojo-water-tank-vertical-2700l-green",FS),
("JoJo vertical 2,400 L (special)",2400,"Easy Build / Chamberlain",2395.95,"Promo to 5 Nov 2026","https://www.cataloguespecials.co.za/specials/tank",FS),
("Eco Water Tank vertical 2,050 L (special)",2050,"BUCO (Plett branch)",1999,"Promo 26 Oct–8 Nov 2026","https://www.cataloguespecials.co.za/specials/tank",FS),
("Eco Water Tank 2,750 L (special)",2750,"Boxer Build",2399.99,"Promo to 8 Nov 2026","https://www.cataloguespecials.co.za/specials/tank",FS),
("JoJo MultiSlim 2,500 L (slimline)",2500,"Mr Kok",11681,"Slim – fits narrow paths; very expensive/L","https://www.mrkokonline.com/products/jojo-tanks/",FP),
("JoJo Slim 2,200 L",2200,"Agri4All",4600,"Slimline","https://agri4all.com/product/2200l-slim-water-tank-jojo-south-africa",FS),
("JoJo vertical 4,750 L",4750,"Mr Kok",5789,"","https://www.mrkokonline.com/products/jojo-tanks/",FP),
("JoJo vertical 5,250 L",5250,"Mr Kok",6222,"Ø~1.8 m; hand-placeable","https://www.mrkokonline.com/products/jojo-tanks/",FP),
("JoJo vertical 5,250 L (special)",5250,"Chamberlain",5699,"Promo ended 1 Nov 2026","https://www.cataloguespecials.co.za/specials/tank",FS),
("JoJo low-profile 5,000 L",5000,"Mr Kok",8931,"W 2.23 m x H 1.56 m – good under height limits","https://www.mrkokonline.com/products/jojo-tanks/",FP),
("JoJo low-profile 5,000 L",5000,"STEP",10499.99,"","https://www.stepbuildingsupplies.co.za/products/jojo-tank-jojo-standard-low-profile-tank-5000l",FS),
("JoJo vertical 10,000 L",10000,"Mr Kok",14817,"Ø2.2 x H3.08 m, ~180 kg","https://www.mrkokonline.com/products/jojo-tanks/",FP),
("JoJo vertical 10,000 L",10000,"STEP",17699.99,"","https://www.stepbuildingsupplies.co.za/collections/jojo-tanks-specials?constraint=",FS),
("JoJo vertical 10,000 L",10000,"Leroy Merlin",20999,"Gauteng only","https://leroymerlin.co.za/jojo-water-tank-green-10-000-litre-81433712",FS),
("AquaTanks vertical 10,000 L",10000,"Aqua Tanks",15999,"8-yr warranty","https://aqua-tanks.co.za/shop/vertical-tanks/aquatanks-vertical-water-tank-10000l/",FS),
("JoJo low-profile 10,000 L",10000,"Mr Kok",19088,"","https://www.mrkokonline.com/products/jojo-tanks/",FP),
("Bushman (brand)",0,"—",None,"Bushman Tanks is an AUSTRALIAN/US brand – no SA retail found. SA equivalents: JoJo, Eco Tanks, AquaTanks, Nel Tanks, RotoTank.","https://www.bushmantanks.com.au/information/water-tank-prices",FS)]
r=3
for t in tanks:
    for i,v in enumerate([t[0],t[1],t[2],t[3],None,t[4],t[5],t[6]],1): wt.cell(row=r,column=i,value=v)
    if t[3]: wt.cell(row=r,column=5,value=f"=D{r}/B{r}").number_format='0.00'
    wt.cell(row=r,column=4).number_format='#,##0.00'; r+=1
r+=1
wt.cell(row=r,column=1,value="Pipe comparison (PVC vs LDPE vs HDPE)").font=Font(bold=True,size=13); r+=1
ph=["Application","Material","Spec","Supplier","Price ZAR","Unit","R per m","Verdict","URL"]
for i,h in enumerate(ph,1):
    c=wt.cell(row=r,column=i,value=h); c.font=hf; c.fill=hfill
r+=1
pipes=[("Borehole rising main / pressure","HDPE PE100","50 mm PN10","Hurricane Pumps",2357.50,"100 m",100,"BEST: cheapest/m, 10 bar, flexible, few joints","https://hurricanepumps.co.za/product/hdpp05010-100-hdpe-pipe-50mm-class-10-100m/"),
("Borehole rising main / pressure","HDPE PE100","50 mm PN10","SID Manufacturing",2479.69,"100 m",100,"","https://www.sidmanufacturing.co.za/shop/category/high-pressure-products-hdpe-pipes-hdpe-class-10-363"),
("Borehole rising main / pressure","LDPE","50 mm ID Class 6","SID Manufacturing",3565.74,"100 m",100,"AVOID: dearer and only 6 bar","https://www.sidmanufacturing.co.za/shop/category/low-pressure-products-ldpe-pipes-ldpe-class-6-399"),
("Borehole rising main / pressure","LDPE","50 mm ID Class 6","AfriPumps",3998.71,"100 m",100,"","https://www.afripumps.co.za/product/ldpe-pipe-50mm-id-class-6/"),
("Buried pressure run","uPVC","50 mm Class 9","SID Manufacturing",150.08,"6 m",6,"OK for straight buried runs; brittle; not for drop pipe; no saving vs HDPE","https://www.sidmanufacturing.co.za/shop/category/pvc-products-upvc-pipes-466"),
("Buried pressure run","uPVC","50 mm Class 9","Chamberlain",235,"6 m",6,"","https://www.chamberlains.co.za/upvc-class-9-pipe-plain-ended-50mm-x-6m-class-9-socket-ended-380-09050-1094936"),
("Gravity rain/drain","uPVC","110 mm Class 6","SID Manufacturing",400.50,"6 m",6,"Spec item","https://www.sidmanufacturing.co.za/shop/category/pvc-products-upvc-pipes-upvc-class-6-469"),
("Gravity rain/drain","uPVC UG (SABS)","110 mm 100 kPa","K.Carrim",219,"6 m",6,"CHEAPER for gravity lines","https://carrimonline.co.za/product/pvc-110mm-underground-pipe-6m-100kpa-sabs/"),
("Gravity rain/drain","uPVC UG","110 mm","U-Build",159.99,"6 m",6,"Cheapest found","https://u-build.co.za/shop/u-build/plumbing/drainage-pipe-fittings/u-g-pipe-110mm-6mt/"),
("Subsoil drain","HDPE slotted corrugated","110 mm","Inframat",300,"6 m",6,"Flexible, suits slope","https://www.inframat.co.za/collections/geopipes"),
("Irrigation laterals","LDPE dripline","16 mm PC","Aquamart (Toro)",1180,"100 m",100,"LDPE is the norm for drip/laterals","https://www.aquamart.co.za/product/toro-landscape-drip-pc-16mm2-4l-h33cm-spacing-100m/")]
for p in pipes:
    for i,v in enumerate([p[0],p[1],p[2],p[3],p[4],p[5],None,p[7],p[8]],1): wt.cell(row=r,column=i,value=v)
    wt.cell(row=r,column=7,value=f"=E{r}/{p[6]}").number_format='0.00'; r+=1
for i,w in enumerate([34,16,22,24,14,40,48,30,50],1): wt.column_dimensions[get_column_letter(i)].width=w

# Compliance
wc=wb.create_sheet("Compliance",2)
comp=[("Topic","Standard / rule","Relevance"),
("Drinking water quality","SANS 241-1:2015","EC limit ≤170 mS/m; borehole at 595 mS/m fails. Verify treated water by lab before potable use."),
("Water tanks","SANS 1731:2017","Rotomoulded potable tanks (JoJo complies) – prefer SANS 1731-marked tanks."),
("Water installations","SANS 10252-1; SANS 10400-P","Plumbing design; registered plumber + PIRB Plumbing COC."),
("Alternative water / cross-connection","Bitou Municipality water by-laws; SANS 10252-1","Rain/borehole systems must not connect to municipal supply without approved backflow (RPZ) and may need registration; label non-potable outlets."),
("Borehole registration","National Water Act 36 of 1998 (Schedule 1 use)","Domestic use usually Schedule 1; check DWS registration/General Authorisation."),
("Stormwater / servitude","SANS 10400-R; municipal stormwater by-laws","No overflow/brine/discharge concentrated into eastern servitude gully; attenuate & dissipate."),
("Retaining walls","SANS 10400-K/H; NHBRC","Walls >1 m (or surcharged) need engineer sign-off."),
("Electrical","SANS 10142-1; OHS Act Electrical Installation Regs","Electrician COC mandatory; RCD on all pump circuits; SPD recommended; buried cable SWA at ≥500 mm."),
("Pumps (electrical safety)","NRCS compulsory spec VC 8055 (IEC/SANS 60335-2-41)","Mains-powered pumps sold in SA need NRCS Letter of Authority – ask supplier for LOA no."),
("Water treatment devices","No NRCS compulsory spec for filters; NSF/ANSI 42/53/58 claims voluntary","Electrical parts of RO/UV/ozone units fall under VC 8055 – request LOA."),
("Fire equipment","SANS 543 (hose reels), SANS 1910 (extinguishers), SANS 10400-T, SANS 10105-1 (service)","Domestic dwelling not required to have hose reels; voluntary fire point. Extinguishers serviced annually by SAQCC-registered firm."),
("Veld fire","National Veld and Forest Fire Act 101 of 1998","Firebreak duties; join local Fire Protection Association (Southern Cape FPA)."),
("Overhead lines","OHS Act / Eskom clearances","Keep ladders, pipe lengths and tanks well clear of street overhead lines during manual handling.")]
for r_,row in enumerate(comp,1):
    for i,v in enumerate(row,1):
        c=wc.cell(row=r_,column=i,value=v); c.alignment=Alignment(wrap_text=True,vertical="top")
        if r_==1: c.font=hf; c.fill=hfill
for i,w in enumerate([30,45,90],1): wc.column_dimensions[get_column_letter(i)].width=w
wb.save("/workspace/artifacts/components_inventory.xlsx")
print("ok")

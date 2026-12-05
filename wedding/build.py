"""Wedding Budget Planner (Excel + Google Sheets). python3 build.py -> out/Wedding_Budget_Planner.xlsx"""
import datetime as dt, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule, CellIsRule
from openpyxl.chart import BarChart, DoughnutChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.drawing.image import Image as XImg
from openpyxl.comments import Comment

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "..", "galentine", "assets")
RED, ROSE, PINK, BLUSH, CREAM, INK, GREY = "C8364E", "E87A8E", "F4B6C2", "FDEEF1", "FFF9F5", "4A2C32", "8A7A7D"
HEAD, BODY = "Georgia", "Arial"
thin = Side(style="thin", color=PINK)
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
NUM = '#,##0.00;-#,##0.00;"–"'
DATE = "dd mmm yyyy"
fill = lambda c: PatternFill("solid", fgColor=c)

CATS = [("Venue", .25), ("Catering & Drinks", .20), ("Photography & Video", .12), ("Attire & Beauty", .09),
        ("Flowers & Decor", .08), ("Music & Entertainment", .06), ("Honeymoon", .05), ("Rings", .03),
        ("Stationery", .02), ("Cake & Desserts", .02), ("Transport", .02), ("Favours & Gifts", .02),
        ("Officiant & Fees", .01), ("Other & Buffer", .03)]
NE, NG, NV = 150, 300, 40           # rows for expenses, guests, vendors
E0, E1 = 5, 5 + NE - 1              # expenses data rows
G0, G1 = 5, 5 + NG - 1
V0, V1 = 5, 5 + NV - 1

wb = Workbook()


def base(ws, title, sub, widths, tab=PINK):
    ws.sheet_properties.tabColor = tab
    ws.sheet_view.showGridLines = False
    for col, w in widths.items():
        ws.column_dimensions[col].width = w
    ws.column_dimensions["A"].width = 3
    ws["B1"] = title; ws["B1"].font = Font(name=HEAD, size=24, italic=True, color=RED)
    ws["B2"] = sub; ws["B2"].font = Font(name=BODY, size=10, color=GREY)
    ws.row_dimensions[1].height = 38


def header(ws, row, cols, labels):
    for c, t in zip(cols, labels):
        x = ws[f"{c}{row}"]; x.value = t
        x.font = Font(name=BODY, size=10, bold=True, color="FFFFFF"); x.fill = fill(ROSE)
        x.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True); x.border = BOX
    ws.row_dimensions[row].height = 30


def body(ws, r0, r1, cols, inputs, fmts={}):
    for r in range(r0, r1 + 1):
        for c in cols:
            x = ws[f"{c}{r}"]; x.border = BOX; x.font = Font(name=BODY, size=10, color=INK)
            x.fill = fill(BLUSH if c in inputs else CREAM)
            x.alignment = Alignment(vertical="center", horizontal="center" if c in fmts.get("center", "") else None)
            if c in fmts.get("num", ""): x.number_format = NUM
            if c in fmts.get("date", ""): x.number_format = DATE


def dv(ws, formula, rng):
    d = DataValidation(type="list", formula1=formula, allow_blank=True); ws.add_data_validation(d); d.add(rng)


def pic(ws, name, anchor, w):
    p = os.path.join(ASSETS, name + ".png")
    im = XImg(p); k = w / im.width; im.width, im.height = w, im.height * k; ws.add_image(im, anchor)


# ------------------------------------------------------------------ Lists (hidden)
L = wb.active; L.title = "Lists"
for i, (c, p) in enumerate(CATS, 1):
    L[f"A{i}"] = c
for i, v in enumerate(["Yes", "No", "Pending"], 1): L[f"B{i}"] = v
for i, v in enumerate(["Partner 1", "Partner 2", "Both"], 1): L[f"C{i}"] = v
for i, v in enumerate(["Family", "Friends", "Work", "Other"], 1): L[f"D{i}"] = v
for i, v in enumerate(["Meat", "Fish", "Vegetarian", "Vegan", "Kids"], 1): L[f"E{i}"] = v
CATL = f"Lists!$A$1:$A${len(CATS)}"

# ------------------------------------------------------------------ Start Here
S = wb.create_sheet("Start Here", 0)
base(S, "Wedding Budget Planner", "Plan your budget, guests, vendors and to-dos in one place", {"B": 26, "C": 80})
S.sheet_properties.tabColor = RED
steps = [
    ("1 · Dashboard", "Type your names, wedding date and total budget in the pink cells at the top. Everything else updates on its own."),
    ("2 · Budget split", "On the Dashboard, change the suggested % for each category to fit your plans. The % column should add up to 100%."),
    ("3 · Expenses", "Add every cost: pick a category, then fill in the estimate. Add the actual price once you book, and what you have paid so far."),
    ("4 · Guests", "List your guests and track RSVPs, plus-ones, meals, tables, gifts and thank-you notes."),
    ("5 · Vendors", "Keep contacts, quotes, deposits and contract status for every vendor in one place."),
    ("6 · Checklist", "Work through the planning timeline and mark each task as done."),
]
r = 4
for a, b in steps:
    S[f"B{r}"] = a; S[f"B{r}"].font = Font(name=HEAD, size=12, bold=True, color=RED)
    S[f"C{r}"] = b; S[f"C{r}"].font = Font(name=BODY, size=10, color=INK); S[f"C{r}"].alignment = Alignment(wrap_text=True, vertical="center")
    S.row_dimensions[r].height = 34; r += 1
r += 1
S[f"B{r}"] = "Colour key"; S[f"B{r}"].font = Font(name=HEAD, size=12, bold=True, color=RED); r += 1
for txt, col in [("Pink cells: type here", BLUSH), ("Cream cells: calculated for you, no need to type", CREAM)]:
    S[f"B{r}"].fill = fill(col); S[f"B{r}"].border = BOX
    S[f"C{r}"] = txt; S[f"C{r}"].font = Font(name=BODY, size=10, color=INK); r += 1
r += 1
tips = ["The grey sample rows show how to fill things in. Type over them or delete them.",
        "Works in any currency: just type your amounts. Use the same currency everywhere.",
        "Google Sheets: open sheets.google.com, then File > Import > Upload this file. Excel: just open it.",
        "Please don't type over the cream cells: they hold the formulas.",
        "The suggested budget split is a general starting point, not financial advice. Change it to fit your wedding."]
S[f"B{r}"] = "Good to know"; S[f"B{r}"].font = Font(name=HEAD, size=12, bold=True, color=RED); r += 1
for t in tips:
    S[f"C{r}"] = "♡  " + t; S[f"C{r}"].font = Font(name=BODY, size=10, color=INK); S[f"C{r}"].alignment = Alignment(wrap_text=True)
    S.row_dimensions[r].height = 28; r += 1
pic(S, "Rose_Bouquet", "D2", 190); pic(S, "Ring", "D13", 120)
S.column_dimensions["D"].width = 30

# ------------------------------------------------------------------ Expenses
X = wb.create_sheet("Expenses")
base(X, "Expenses", "Every cost in one list. Pink cells are yours to fill in.",
     {"B": 30, "C": 22, "D": 22, "E": 14, "F": 14, "G": 14, "H": 14, "I": 14, "J": 12, "K": 34})
header(X, 4, "BCDEFGHIJK", ["Item", "Category", "Vendor", "Estimated", "Actual", "Paid so far", "Still to pay", "Due date", "Status", "Notes"])
body(X, E0, E1, "BCDEFGHIJK", "BCDEFGIK", {"num": "EFGH", "date": "I", "center": "J"})
for r in range(E0, E1 + 1):
    X[f"H{r}"] = f'=IF(AND(E{r}="",F{r}=""),"",IF(F{r}<>"",F{r},E{r})-G{r})'
    X[f"J{r}"] = f'=IF(H{r}="","",IF(H{r}<=0,"Paid",IF(AND(I{r}<>"",I{r}<TODAY()),"Overdue","To pay")))'
dv(X, CATL, f"C{E0}:C{E1}")
X.conditional_formatting.add(f"J{E0}:J{E1}", CellIsRule(operator="equal", formula=['"Overdue"'], font=Font(color=RED, bold=True)))
X.conditional_formatting.add(f"J{E0}:J{E1}", CellIsRule(operator="equal", formula=['"Paid"'], font=Font(color="5B8C5A", bold=True)))
X.freeze_panes = "C5"
today = dt.date(2027, 1, 15)
SAMPLE_E = [("Reception venue", "Venue", "Rosewood Manor", 9000, 9500, 3000, dt.date(2027, 6, 1)),
            ("Dinner and drinks, 100 guests", "Catering & Drinks", "Bloom Catering", 7500, None, 1500, dt.date(2027, 7, 1)),
            ("Photographer, full day", "Photography & Video", "Lumi Studio", 2800, 2600, 2600, None),
            ("Wedding dress", "Attire & Beauty", "", 1800, None, 0, dt.date(2027, 4, 15)),
            ("Bouquets and centrepieces", "Flowers & Decor", "Petal & Stem", 2200, None, 500, dt.date(2027, 8, 1)),
            ("Invitations", "Stationery", "", 350, 320, 320, None)]
for i, (a, b, c, e, f, g, d) in enumerate(SAMPLE_E):
    r = E0 + i
    for col, v in zip("BCDEFG", (a, b, c or None, e, f, g)):
        X[f"{col}{r}"] = v
    X[f"I{r}"] = d
    for col in "BCDEFGI":
        X[f"{col}{r}"].font = Font(name=BODY, size=10, italic=True, color=GREY)
X[f"B{E0}"].comment = Comment("Sample row: type over it or delete it.", "Planner")

# ------------------------------------------------------------------ Guests
G = wb.create_sheet("Guests")
base(G, "Guest List", "RSVPs, meals, tables, gifts and thank-you notes",
     {"B": 26, "C": 12, "D": 12, "E": 26, "F": 30, "G": 11, "H": 10, "I": 13, "J": 22, "K": 8, "L": 22, "M": 12, "N": 10})
header(G, 4, "BCDEFGHIJKLMN", ["Guest name", "Side", "Group", "Email / phone", "Address", "RSVP", "Plus one", "Meal",
                               "Dietary notes", "Table", "Gift", "Thank-you sent", "Head count"])
body(G, G0, G1, "BCDEFGHIJKLMN", "BCDEFGHIJKLM", {"center": "CDGHIKMN"})
for r in range(G0, G1 + 1):
    G[f"N{r}"] = f'=IF(B{r}="","",IF(G{r}="Yes",1+IF(H{r}="Yes",1,0),0))'
dv(G, "Lists!$C$1:$C$3", f"C{G0}:C{G1}"); dv(G, "Lists!$D$1:$D$4", f"D{G0}:D{G1}")
dv(G, "Lists!$B$1:$B$3", f"G{G0}:G{G1}"); dv(G, "Lists!$B$1:$B$2", f"H{G0}:H{G1}")
dv(G, "Lists!$E$1:$E$5", f"I{G0}:I{G1}"); dv(G, "Lists!$B$1:$B$2", f"M{G0}:M{G1}")
for val, col in [("Yes", "5B8C5A"), ("No", RED), ("Pending", "C98A2B")]:
    G.conditional_formatting.add(f"G{G0}:G{G1}", CellIsRule(operator="equal", formula=[f'"{val}"'], font=Font(color=col, bold=True)))
G.freeze_panes = "C5"
for i, row in enumerate([("Emma Johnson", "Partner 1", "Family", "Yes", "Yes", "Fish"), ("Liam Carter", "Partner 2", "Friends", "Pending", "No", None),
                         ("Sofia Martins", "Both", "Friends", "Yes", "No", "Vegetarian"), ("Noah Williams", "Partner 2", "Work", "No", "No", None)]):
    for col, v in zip("BCDGHI", row):
        G[f"{col}{G0 + i}"] = v; G[f"{col}{G0 + i}"].font = Font(name=BODY, size=10, italic=True, color=GREY)

# ------------------------------------------------------------------ Vendors
V = wb.create_sheet("Vendors")
base(V, "Vendors", "Contacts, quotes, deposits and contracts",
     {"B": 24, "C": 22, "D": 18, "E": 16, "F": 26, "G": 24, "H": 13, "I": 13, "J": 14, "K": 11, "L": 9, "M": 34})
header(V, 4, "BCDEFGHIJKLM", ["Vendor", "Category", "Contact name", "Phone", "Email", "Website / social", "Quote", "Deposit",
                              "Deposit due", "Contract signed", "Rating (1-5)", "Notes"])
body(V, V0, V1, "BCDEFGHIJKLM", "BCDEFGHIJKLM", {"num": "HI", "date": "J", "center": "KL"})
dv(V, CATL, f"C{V0}:C{V1}"); dv(V, "Lists!$B$1:$B$2", f"K{V0}:K{V1}")
d5 = DataValidation(type="whole", operator="between", formula1="1", formula2="5", allow_blank=True); V.add_data_validation(d5); d5.add(f"L{V0}:L{V1}")
V.freeze_panes = "C5"
for i, row in enumerate([("Rosewood Manor", "Venue", "Claire", 9500, 3000, dt.date(2027, 2, 1), "Yes", 5),
                         ("Bloom Catering", "Catering & Drinks", "Marco", 7800, 1500, dt.date(2027, 3, 1), "No", 4)]):
    for col, v in zip("BCDHIJKL", row):
        V[f"{col}{V0 + i}"] = v; V[f"{col}{V0 + i}"].font = Font(name=BODY, size=10, italic=True, color=GREY)

# ------------------------------------------------------------------ Checklist
C = wb.create_sheet("Checklist")
base(C, "Planning Checklist", "Mark each task as done and watch your progress grow", {"B": 20, "C": 58, "D": 10, "E": 36})
TASKS = {
    "12+ months before": ["Set your total budget", "Choose a rough guest count", "Pick a season or date", "Research and book the venue",
                          "Choose your wedding party", "Start a wedding email and folder"],
    "9-12 months before": ["Book the photographer and videographer", "Book the caterer", "Book music or a DJ", "Start dress and attire shopping",
                           "Send save-the-dates", "Book a block of hotel rooms for guests"],
    "6-9 months before": ["Book the florist", "Order the wedding dress", "Plan the ceremony with your officiant", "Book transport",
                          "Start planning the honeymoon", "Create your gift registry"],
    "4-6 months before": ["Order invitations", "Choose the cake", "Book hair and make-up", "Buy the rings",
                          "Plan the rehearsal dinner", "Order favours and gifts"],
    "2-3 months before": ["Send invitations", "Have dress fittings", "Finalise the menu", "Write your vows", "Get the marriage licence"],
    "1 month before": ["Chase missing RSVPs", "Make the seating plan", "Confirm every vendor", "Final dress fitting",
                       "Give the final head count to the caterer", "Pay remaining balances"],
    "Week of the wedding": ["Pack for the honeymoon", "Prepare vendor tips in envelopes", "Hand over the day-of timeline", "Relax and enjoy!"],
    "After the wedding": ["Send thank-you notes", "Return rentals", "Order your album"],
}
header(C, 6, "BCDE", ["When", "Task", "Done", "Notes"])
r = 7
for when, ts in TASKS.items():
    for t in ts:
        C[f"B{r}"] = when; C[f"C{r}"] = t; r += 1
C0, C1 = 7, r - 1
body(C, C0, C1, "BCDE", "BCDE", {"center": "D"})
for rr in range(C0, C1 + 1):
    C[f"B{rr}"].font = Font(name=BODY, size=10, bold=True, color=ROSE)
dv(C, "Lists!$B$1:$B$2", f"D{C0}:D{C1}")
C.conditional_formatting.add(f"B{C0}:E{C1}", FormulaRule(formula=[f'$D{C0}="Yes"'], font=Font(color="A89A9C", strike=True), fill=fill("F3F0F0")))
for rr in (C0, C0 + 1):
    C[f"D{rr}"] = "Yes"; C[f"D{rr}"].font = Font(name=BODY, size=10, italic=True, color=GREY)
C["B4"] = "Progress"; C["B4"].font = Font(name=HEAD, size=12, bold=True, color=RED)
C["C4"] = f'=IFERROR(COUNTIF(D{C0}:D{C1},"Yes")/COUNTA(C{C0}:C{C1}),0)'
C["C4"].number_format = "0%"; C["C4"].font = Font(name=HEAD, size=16, bold=True, color=RED); C["C4"].alignment = Alignment(horizontal="left")
C.freeze_panes = "B7"

# ------------------------------------------------------------------ Dashboard
D = wb.create_sheet("Dashboard", 1)
base(D, "Our Wedding", "Your budget at a glance. Type in the pink cells.",
     {"B": 24, "C": 17, "D": 16, "E": 17, "F": 16, "G": 16, "H": 16, "I": 4, "J": 16})
D.sheet_properties.tabColor = RED
for i, (lab, fmt) in enumerate([("Names", None), ("Wedding date", DATE), ("Total budget", NUM)]):
    r = 4 + i
    D[f"B{r}"] = lab; D[f"B{r}"].font = Font(name=BODY, size=10, bold=True, color=INK)
    D.merge_cells(f"C{r}:D{r}")
    x = D[f"C{r}"]; x.fill = fill(BLUSH); x.border = BOX; x.font = Font(name=HEAD, size=12, color=INK)
    if fmt: x.number_format = fmt
D["C4"] = "Anna & James"; D["C5"] = dt.date(2027, 9, 18); D["C6"] = 30000
for c in ("C4", "C5", "C6"):
    D[c].font = Font(name=HEAD, size=12, italic=True, color=GREY)
D["F4"] = "Days to go"; D["F4"].font = Font(name=BODY, size=10, bold=True, color=ROSE)
D["F5"] = '=IF(C5="","",MAX(0,C5-TODAY()))'; D["F5"].number_format = "0"
D["F5"].font = Font(name=HEAD, size=26, bold=True, color=RED)
D["G4"] = "Planning done"; D["G4"].font = Font(name=BODY, size=10, bold=True, color=ROSE)
D["G5"] = "=Checklist!C4"; D["G5"].number_format = "0%"; D["G5"].font = Font(name=HEAD, size=26, bold=True, color=RED)

ER = lambda c: f"Expenses!${c}${E0}:${c}${E1}"
CARDS = [("Total budget", "=C6"),
         ("Expected cost", f"=SUM({ER('F')})+SUMPRODUCT(({ER('F')}=\"\")*{ER('E')})"),
         ("Left in budget", "=C6-C10"),
         ("Paid so far", f"=SUM({ER('G')})"),
         ("Still to pay", f"=SUM({ER('H')})"),
         ("Due in 30 days", f'=SUMIFS({ER("H")},{ER("I")},">="&TODAY(),{ER("I")},"<="&TODAY()+30)')]
cols = "BCDEFG"
for i, (lab, f) in enumerate(CARDS):
    c = cols[i]
    D[f"{c}9"] = lab; D[f"{c}9"].font = Font(name=BODY, size=9, bold=True, color="FFFFFF"); D[f"{c}9"].fill = fill(ROSE)
    D[f"{c}9"].alignment = Alignment(horizontal="center")
    D[f"{c}10"] = f; D[f"{c}10"].number_format = NUM; D[f"{c}10"].fill = fill(CREAM); D[f"{c}10"].border = BOX
    D[f"{c}10"].font = Font(name=HEAD, size=15, bold=True, color=RED); D[f"{c}10"].alignment = Alignment(horizontal="center")
D.row_dimensions[10].height = 34
D.conditional_formatting.add("D10", CellIsRule(operator="lessThan", formula=["0"], fill=fill("F8D0D6")))

GR = lambda c: f"Guests!${c}${G0}:${c}${G1}"
D["B12"] = "Guests"; D["B12"].font = Font(name=HEAD, size=13, bold=True, italic=True, color=RED)
for i, (lab, f) in enumerate([("Invited", f"=COUNTA({GR('B')})"), ("Attending (with plus ones)", f"=SUM({GR('N')})"),
                              ("Declined", f'=COUNTIF({GR("G")},"No")'), ("Waiting to hear", f'=COUNTA({GR("B")})-COUNTIF({GR("G")},"Yes")-COUNTIF({GR("G")},"No")'),
                              ("Thank-you notes sent", f'=COUNTIF({GR("M")},"Yes")')]):
    r = 13 + i
    D[f"B{r}"] = lab; D[f"B{r}"].font = Font(name=BODY, size=10, color=INK)
    D[f"C{r}"] = f; D[f"C{r}"].font = Font(name=HEAD, size=12, bold=True, color=RED); D[f"C{r}"].alignment = Alignment(horizontal="center")
    D[f"C{r}"].fill = fill(CREAM); D[f"C{r}"].border = BOX

T0 = 20
D[f"B{T0 - 1}"] = "Budget by category"; D[f"B{T0 - 1}"].font = Font(name=HEAD, size=13, bold=True, italic=True, color=RED)
header(D, T0, "BCDEFGH", ["Category", "Budget %", "Allocated", "Expected cost", "Paid", "Difference", "Status"])
T1 = T0 + len(CATS)
body(D, T0 + 1, T1, "BCDEFGH", "C", {"num": "DEFG", "center": "H"})
for i, (cat, p) in enumerate(CATS):
    r = T0 + 1 + i
    D[f"B{r}"] = cat; D[f"C{r}"] = p; D[f"C{r}"].number_format = "0%"
    D[f"D{r}"] = f"=$C$6*C{r}"
    D[f"E{r}"] = f'=SUMIFS({ER("F")},{ER("C")},B{r})+SUMPRODUCT(({ER("C")}=B{r})*({ER("F")}="")*{ER("E")})'
    D[f"F{r}"] = f'=SUMIFS({ER("G")},{ER("C")},B{r})'
    D[f"G{r}"] = f"=D{r}-E{r}"
    D[f"H{r}"] = f'=IF(E{r}=0,"",IF(G{r}<0,"Over","On track"))'
tr = T1 + 1
D[f"B{tr}"] = "Total"
for c, f in [("C", f"=SUM(C{T0 + 1}:C{T1})"), ("D", f"=SUM(D{T0 + 1}:D{T1})"), ("E", f"=SUM(E{T0 + 1}:E{T1})"),
             ("F", f"=SUM(F{T0 + 1}:F{T1})"), ("G", f"=D{tr}-E{tr}")]:
    D[f"{c}{tr}"] = f; D[f"{c}{tr}"].number_format = "0%" if c == "C" else NUM
for c in "BCDEFGH":
    D[f"{c}{tr}"].font = Font(name=BODY, size=10, bold=True, color=RED); D[f"{c}{tr}"].fill = fill(PINK); D[f"{c}{tr}"].border = BOX
D.conditional_formatting.add(f"H{T0 + 1}:H{T1}", CellIsRule(operator="equal", formula=['"Over"'], font=Font(color=RED, bold=True)))
D.conditional_formatting.add(f"H{T0 + 1}:H{T1}", CellIsRule(operator="equal", formula=['"On track"'], font=Font(color="5B8C5A", bold=True)))
D.conditional_formatting.add(f"G{T0 + 1}:G{tr}", CellIsRule(operator="lessThan", formula=["0"], font=Font(color=RED, bold=True)))
D.conditional_formatting.add(f"C{tr}", FormulaRule(formula=[f"ROUND(C{tr},4)<>1"], fill=fill("F8D0D6")))
D[f"B{tr + 1}"] = "The Budget % column should add up to 100%. The suggested split is only a starting point: change it to fit your plans."
D[f"B{tr + 1}"].font = Font(name=BODY, size=8, italic=True, color=GREY)

ch = BarChart(); ch.type = "bar"; ch.style = 10; ch.title = "Allocated vs expected"
ch.add_data(Reference(D, min_col=4, max_col=5, min_row=T0, max_row=T1), titles_from_data=True)
ch.set_categories(Reference(D, min_col=2, min_row=T0 + 1, max_row=T1))
ch.series[0].graphicalProperties.solidFill = PINK; ch.series[0].graphicalProperties.line.noFill = True
ch.series[1].graphicalProperties.solidFill = RED; ch.series[1].graphicalProperties.line.noFill = True
ch.y_axis.scaling.orientation = "minMax"; ch.x_axis.scaling.orientation = "maxMin"
ch.height, ch.width = 11, 15
ch.roundedCorners = False; ch.legend.position = "b"; ch.legend.overlay = False; ch.title.overlay = False
ch.x_axis.delete = False; ch.y_axis.delete = False; ch.y_axis.majorGridlines = None; ch.y_axis.numFmt = "#,##0"
D.add_chart(ch, "J19")

dn = DoughnutChart(); dn.title = "Where the money goes"; dn.holeSize = 55
dn.add_data(Reference(D, min_col=5, min_row=T0, max_row=T1), titles_from_data=True)
dn.set_categories(Reference(D, min_col=2, min_row=T0 + 1, max_row=T1))
from openpyxl.chart.series import DataPoint
PAL = ["C8364E", "E87A8E", "F4B6C2", "F9D3DB", "A8243C", "F09AAA", "D9667B", "FBE3E8", "B85C6E", "EFC5CD", "8E2A3B", "F6A8B6", "DC8C9A", "FAD6DC"]
for i, c in enumerate(PAL[:len(CATS)]):
    pt = DataPoint(idx=i); pt.graphicalProperties.solidFill = c; pt.graphicalProperties.line.solidFill = "FFFFFF"; dn.series[0].dPt.append(pt)
dn.height, dn.width = 9, 15; dn.roundedCorners = False; dn.legend.position = "r"; dn.legend.overlay = False; dn.title.overlay = False
D.add_chart(dn, "J2")
pic(D, "Rose_Bouquet", "H3", 110)
D.freeze_panes = "A3"

if os.environ.get("DEMO"):
    MORE_E = [("Ceremony venue fee", "Venue", "St Mary's Garden", 800, 800, 800, None), ("Wine and bar package", "Catering & Drinks", "Bloom Catering", 2500, None, 0, dt.date(2027, 7, 1)),
              ("Videographer", "Photography & Video", "Frame & Film", 1900, None, 400, dt.date(2027, 5, 10)), ("Suit and shoes", "Attire & Beauty", "", 700, 650, 650, None),
              ("Hair and make-up", "Attire & Beauty", "Glow Studio", 450, None, 100, dt.date(2027, 9, 1)), ("DJ and lighting", "Music & Entertainment", "Night Owl DJs", 1600, 1500, 300, dt.date(2027, 8, 20)),
              ("Wedding rings", "Rings", "", 900, None, 0, dt.date(2027, 6, 30)), ("Three-tier cake", "Cake & Desserts", "Sugar Bloom", 550, None, 100, dt.date(2027, 9, 1)),
              ("Vintage car", "Transport", "Classic Rides", 450, None, 0, dt.date(2027, 9, 1)), ("Guest favours", "Favours & Gifts", "", 300, None, 0, None),
              ("Marriage licence", "Officiant & Fees", "", 120, 120, 120, None), ("Honeymoon flights", "Honeymoon", "", 1400, None, 0, dt.date(2027, 3, 1))]
    for i, (a, b, c, e, f, g, d) in enumerate(MORE_E):
        r = E0 + len(SAMPLE_E) + i
        for col, v in zip("BCDEFGI", (a, b, c or None, e, f, g, d)):
            X[f"{col}{r}"] = v
    names = ["Olivia Brown", "Lucas Silva", "Mia Thompson", "Ethan Davis", "Ava Wilson", "Mason Clark", "Isla Lewis", "Leo Walker", "Grace Hall",
             "Jack Allen", "Chloe Young", "Henry King", "Lily Wright", "Oscar Scott", "Ella Green", "Theo Baker", "Ruby Adams", "Max Nelson"]
    for i, n in enumerate(names):
        r = G0 + 4 + i
        row = (n, ["Partner 1", "Partner 2", "Both"][i % 3], ["Family", "Friends", "Work"][i % 3], ["Yes", "Yes", "Pending", "No"][i % 4],
               ["Yes", "No"][i % 2], ["Meat", "Fish", "Vegetarian", "Vegan", None][i % 5], (i % 6) + 1)
        for col, v in zip("BCDGHIK", row):
            G[f"{col}{r}"] = v
    for i, row in enumerate([("Lumi Studio", "Photography & Video", "Ines", 2600, 2600, None, "Yes", 5), ("Petal & Stem", "Flowers & Decor", "Rose", 2200, 500, dt.date(2027, 4, 1), "Yes", 5),
                             ("Night Owl DJs", "Music & Entertainment", "Sam", 1500, 300, dt.date(2027, 5, 1), "Yes", 4), ("Sugar Bloom", "Cake & Desserts", "Lea", 550, 100, dt.date(2027, 6, 1), "No", 4),
                             ("Glow Studio", "Attire & Beauty", "Mara", 450, 100, dt.date(2027, 6, 1), "No", 5), ("Classic Rides", "Transport", "Tom", 450, 0, dt.date(2027, 7, 1), "No", 3)]):
        for col, v in zip("BCDHIJKL", row):
            V[f"{col}{V0 + 2 + i}"] = v
    for rr in range(C0, C0 + 9):
        C[f"D{rr}"] = "Yes"

L.sheet_state = "hidden"
for ws in (S, D, X, G, V, C):
    ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
wb.active = 0
os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
wb.save(os.path.join(HERE, "out", "demo.xlsx" if os.environ.get("DEMO") else "Wedding_Budget_Planner.xlsx"))
print("saved")

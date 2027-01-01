from ..config import SITE
from ..components import *  # noqa
from ..content import facts as F
from ..content.videos import by_id
from ..html import esc, md

RATE = 0.065      # assumed 30-year fixed rate for the worked examples
DOWN = 0.20       # assumed down payment


def payment(price):
    loan = price * (1 - DOWN)
    r = RATE / 12
    n = 360
    return loan * r / (1 - (1 + r) ** -n)


def money(x):
    return "${:,.0f}".format(x)


EXAMPLES = [
    ("M/I Homes townhome (Row Home), Phase N1", 410000, 308.43, 1473.49, 2200),
    ("Pulte Scenic-series home on a 42' lot, Phase 1C", 430000, 300.88, 3334.52, 3000),
    ("David Weekley Bungalow on a 45' lot, Phase 1B2", 486000, 305.56, 2091.63, 3200),
    ("David Weekley Classic on a 60' lot, Phase 1B2", 655000, 305.56, 2656.01, 3800),
    ("Cardel Classic on a 60' lot, Phase 1C", 700000, 300.88, 4604.78, 4000),
]

INTRO = (
    "<strong>A SeaFlower home carries four recurring costs on top of the mortgage:</strong> HOA assessments (the Dec 8, 2025 developer sheet estimated $300.88 single-family, "
    "$308.43 townhome and $327.70 villa; David Weekley lists $305.56/month excluding amenity fees as of Dec 23, 2026; confirm current total); a Lake Flores CDD assessment of roughly $1,475 to $4,605 a year "
    "depending on your phase and lot width (confirm the parcel and collection method); illustrative property taxes at 14.5546 mills (2026 adopted district 0302); and homeowner's insurance. "
    "On a $486,000 bungalow with 20% down at 6.5%, that works out to roughly " + "{TOTAL_EXAMPLE}" + " a month on the stated assumptions, before any additional HOA amenity fees. Other baseline figures dated " + F.AS_OF + "."
)

HOA_MD = """
## HOA: what $300.88 a month buys

The SeaFlower Homeowners Association is managed by ICON Management. The table below is the Dec 8, 2025 developer information sheet, not the current adopted HOA budget. Both [David Weekley Bungalow](https://www.davidweekleyhomes.com/new-homes/fl/sarasota/bradenton/seaflower-bungalow-homes) and [Classic](https://www.davidweekleyhomes.com/new-homes/fl/sarasota/bradenton/seaflower-classic-homes) pages listed $305.56/month excluding amenity fees when checked Dec 23, 2026. Do not treat this builder figure as a final assessment for all homes. Confirm the current amount and amenity assessment with ICON. The dated sheet describes 1-Gig fiber internet to every home, front and rear yard landscape maintenance, the parks and trails, and operation of The Garden Club once it opens. The dated townhome and villa estimates also cover exterior maintenance, insurance and reserves on the shared structures.

| Home type | Monthly HOA | What is different |
|---|---|---|
| Single-family home | $300.88 | Yard maintenance front and back, 1-Gig fiber, common areas, Garden Club |
| Townhome (Row Home) | $308.43 | Adds exterior maintenance, insurance and reserves |
| Twin villa (Village Home) | $327.70 | Adds exterior maintenance, insurance and reserves |

Two things to know. First, the December 2025 HOA sheet ties the clubhouse fee abatement to substantial completion of The Garden Club. Ask whether the abatement still applies to the home you are considering. Second, the developer's information sheet calls the budget "conceptual" and the figures "good faith estimates." Ask for the current adopted HOA budget, the CC&Rs and any capital contribution or transfer fee before contract; the capital contribution is not published.

:::trent
Compare apples to apples. Some communities quote a $150 HOA and then charge you $100 a month for internet and $150 for lawn care. SeaFlower bundles both. When buyers compare it to Lakewood Ranch villages, I make them add the lawn and fiber back in before they decide which is cheaper.
:::
"""

CDD_MD = """
## CDD: the line item out-of-state buyers miss

A Community Development District is a special-purpose government that sells tax-exempt bonds to build a community's infrastructure and pays them back through an annual assessment on each lot. At SeaFlower the district is the **Lake Flores Community Development District**, created by Manatee County in January 2022 and managed by Wrathell, Hunt and Associates. It paid for stormwater management, the wetlands and conservation areas, the multi-modal trail, the alleys and the streetlights.

Your assessment has two parts: debt service on the bonds for your phase, and an operations-and-maintenance charge (about $400 a year). On-roll assessments appear as a non-ad valorem line on the Manatee County tax bill, with an early-payment discount where applicable. The FY2027 schedule also lists off-roll assessments; confirm the collection method for your exact parcel. Because the debt is fixed to the lot, it does not go up with your home's value, and it can be prepaid in a lump sum.

The number depends on which phase your lot is in and how wide it is. Phase 1C lots carry the Series 2026 bonds, which is why they are noticeably higher than Phase 1B lots of the same width.
"""

TAX_MD = """
## Property taxes

The [Manatee County Property Appraiser's 2026 final adopted schedule](https://www.manateepao.gov/data/Tax_Roll_Data/Millages/2026%20Final%20Adopted%20Millage%20Rates.pdf) lists **14.5546 mills** for Cedar Hammock Fire Control tax district 0302 (2025: 14.6100; David Weekley's published 14.671 matches 2024). That is about $1,455 per $100,000 of taxable value before exemptions and non-ad valorem charges. Confirm the exact parcel's district and taxable value with the property appraiser; this is an illustrative rate, not a quote for every SeaFlower lot. For qualifying 2026 homesteads, the first $25,000 of exemption applies to school and non-school taxes; the [additional exemption](https://floridarevenue.com/property/Documents/cpi_homestead_exemption.pdf) of up to $26,411 applies only to non-school levies and assessed value above $50,000. [Save Our Homes](https://floridarevenue.com/property/Documents/SaveOurHomes.pdf) limits assessment increases to the lower of 3% or CPI (2.7% for 2026), not increases in the tax bill. Rates and exemptions for future years may differ. Checked Dec 26, 2026.

**2027 update (Jan 1):** [Florida Department of Revenue bulletin PTO 26-21](https://www.floridarevenue.com/property/Documents/PTO_BUL_26-21.pdf) confirms Amendment 3 applies to the 2027 tax roll. For eligible homesteaders who established permanent Florida residency by Dec 31, 2026, the non-school exemption is up to $150,000 in 2027 ($250,000 in 2028); the school exemption remains $25,000. Eligible homesteaders establishing Florida residency on or after Jan 1, 2027 qualify for up to $50,000 for non-school taxes in 2027, with the larger exemption available beginning with their fifth year of exemption under applicable rules. Establishing permanent residency and owning/occupying a qualifying homestead are separate requirements. Confirm your circumstances and 2027 procedures with the [Manatee County Property Appraiser](https://www.manateepao.gov/notice-rel-prop-tax-hx/). These exemptions do not reduce flat district charges. The monthly table above retains its explicitly labeled 2026 tax illustration, not a forecast of 2027 rates or bills.

Two new-construction quirks. If your home was not finished on January 1, your first bill is usually based on the land only, and the following year jumps to the full value; your lender's escrow estimate should already assume the full value, so check it. And you must own and occupy by January 1, then file for homestead by March 1, to get the exemption that year. Buyers closing in December and buyers closing in January live in very different tax years.

:::trent
The single most common budgeting mistake I see: the buyer takes the first year's tax bill on a quick move-in home, which was assessed as dirt, and assumes that is the number. Start with the full completed home value, then use the property appraiser's parcel-specific estimator to account for the actual assessed value, school and non-school exemptions, district and non-ad valorem charges.
:::

## Insurance

Every SeaFlower builder is building to the current Florida Building Code, and the developer's materials describe impact glass or shutters, reinforced block first floors and underground utilities. New construction earns wind-mitigation credits that older homes cannot, so premiums are typically well below the numbers people read about for 1980s houses near the coast. Budget roughly $2,500 to $7,000 a year for a single-family home depending on coverage, elevation and features, and get a real quote from an agent before you go under contract; it is a contingency worth writing in.

Flood insurance depends on the lot's FEMA zone. FEMA's flood hazard layer shows the interior of SeaFlower as Zone X (minimal hazard), with coastal AE and VE zones west of 86th Street and small Zone A pockets near 75th Street. Lenders do not require flood coverage in Zone X, but a Zone X policy is inexpensive and worth pricing three miles from the Gulf. Confirm your specific lot on Manatee County's flood map.
"""

ONE_TIME_MD = """
## One-time costs people forget

- **Earnest money and builder deposits.** Builders typically ask for a deposit at contract (often a percentage of the base price on a to-be-built home) plus deposits on design selections. These are negotiable in amount and, more importantly, in what happens to them if financing falls through. Read the default clause.
- **Lot premiums.** Lake, park, corner and oversize lots carry premiums that are quoted separately from the base price. The same plan can differ by tens of thousands of dollars across the street.
- **Design center and structural options.** Base price buys the base specification. Structural options must be chosen before the slab; finishes come later. This is where budgets drift.
- **Closing costs.** Roughly 2% to 3% of price for a financed purchase, before any builder credit. Most SeaFlower builders tie their biggest closing-cost credits and rate buydowns to their affiliated lender; you are never required to use that lender, and the math should be run both ways.
- **CDD is not an upfront cost.** Unlike an impact fee, the district debt is already spread across the annual assessment. You can prepay it later if you want a lower tax bill.
"""

FAQ = [
    ("Does SeaFlower have a CDD?", "Yes. SeaFlower sits in the Lake Flores Community Development District, created by Manatee County in January 2022. The annual assessment ranges from about $1,475 for a townhome to about $4,605 for a 60-foot lot in Phase 1C, based on the FY2027 adopted budget, with N1 and 1B on-roll and 1C off-roll in the adopted schedule. Confirm parcel and collection method."),
    ("How much is the HOA at SeaFlower?", "The December 2025 developer sheet estimated $300.88 single-family, $308.43 townhome and $327.70 twin villa per month. David Weekley lists $305.56/month excluding amenity fees as checked Dec 23, 2026. The current HOA budget, exact total and clubhouse abatement must be confirmed with ICON."),
    ("What is the property-tax rate at SeaFlower?", "For 2026, the adopted rate in district 0302 (Cedar Hammock Fire Control) is 14.5546 mills, or about $1,455 per $100,000 taxable value before exemptions and non-ad valorem charges. Confirm the parcel district and estimate with the Manatee County Property Appraiser."),
    ("Is the CDD fee the same for every home?", "No. It depends on the phase and lot width. In the FY2027 adopted budget a 50-foot lot is $2,011 in Phase 1B1, $2,280 in Phase 1B2 and $3,899 in Phase 1C. Ask the builder which phase your lot is in."),
    ("Can I prepay the CDD?", "Yes. The bond portion is attached to the lot and can be paid off in a lump sum, which removes the debt-service part of the annual assessment. The operations-and-maintenance portion continues. Ask the district manager, Wrathell, Hunt and Associates, for a payoff figure."),
]


def homestead_monthly_tax(price):
    """Illustrative 2026 district 0302 tax, assessed value assumed equal to price; qualifying homestead only."""
    school = F.TAXES["school_millage"]
    total = F.TAXES["millage"]
    first = min(price, 25000)
    additional = min(max(price - 50000, 0), F.TAXES["homestead_additional"])
    return ((price - first) * school + (price - first - additional) * (total - school)) / 1000 / 12


def pages():
    rows = []
    total_example = None
    for label, price, hoa, cdd, ins in EXAMPLES:
        pi = payment(price)
        tax = homestead_monthly_tax(price)
        total = pi + tax + hoa + cdd / 12 + ins / 12
        if "45' lot, Phase 1B2" in label:
            total_example = total
        rows.append((label, money(price), money(pi), money(tax), money(hoa), money(cdd / 12), money(ins / 12), f"<b>{money(total)}</b>"))
    intro = INTRO.replace("{TOTAL_EXAMPLE}", money(total_example))
    cdd26 = [(p, v) for p, v in F.CDD["fy2026"]]
    cdd27 = [(ph, lot, v) for ph, lot, v in F.CDD["fy2027"]]
    faq_html = "".join(faq_item(q, a, "costs") for q, a in FAQ)
    cdd_video = by_id("8E3fPi_pTcA")
    toc_items = [("worked-examples", "Worked monthly examples"), ("hoa-what-300-88-a-month-buys", "HOA"), ("cdd-the-line-item-out-of-state-buyers-miss", "CDD"), ("cdd-tables", "CDD tables by phase"),
                 ("property-taxes", "Property taxes"), ("insurance", "Insurance"), ("one-time-costs-people-forget", "One-time costs"), ("faq", "FAQ")]
    body = f"""
<section class="page-hero"><div class="container">
  {breadcrumb([("Home", "/"), ("Costs & fees", None)])}
  {eyebrow("Costs, HOA, CDD, taxes and insurance")}
  <h1>What a SeaFlower home <em style="font-style:italic;color:var(--coral-700)">really costs per month</em></h1>
  {speakable(intro)}
  <div class="page-hero__meta">{updated_badge()}<span>Sources: Lake Flores CDD budgets, developer HOA sheet, builder pages, 2026 Manatee millage and Florida Department of Revenue</span></div>
  {independent_note()}
</div></section>

<section class="section section--flush-top reveal"><div class="container"><div class="grid grid-sidebar">
  <div>
    <h2 id="worked-examples">Worked monthly examples</h2>
    <p class="lead">Five real product types at SeaFlower, using the builders' own base prices and the district's own assessment tables. Change the assumptions and the total moves, but the proportions hold.</p>
    {table(["Home", "Price", "Principal & interest", "Taxes", "HOA", "CDD", "Insurance", "Total / month"], rows, cls="pricing-table", numeric_cols=(1, 2, 3, 4, 5, 6, 7),
           note=f"Assumptions: {int(DOWN*100)}% down, 30-year fixed at {RATE*100:.1f}% (builder-lender buydowns are often lower), illustrative 2026 district 0302 taxes at {F.TAXES['millage']} mills; price assumed assessed value with qualifying $25,000 exemption and up to $26,411 additional non-school exemption; no portability or other exemptions, insurance estimated. CDD from the FY2027 adopted budget. Prices are illustrative base prices; lot premiums and options are extra. HOA assumptions use the Dec 2025 sheet except David Weekley’s Dec 23, 2026 builder quote excluding amenity fees; actual dues and amenity charges may differ.")}
    {trent_take("Builders advertise a monthly payment on quick move-ins using a bought-down rate. That payment is real, but it usually leaves out the CDD, which lands in your escrow the first November. Ask for the payment with taxes at full value, CDD included, and insurance quoted. If the rep cannot produce it, I can.")}

    <div class="prose">{md(HOA_MD)}</div>
    <div class="prose">{md(CDD_MD)}</div>

    <h3 id="cdd-tables">Lake Flores CDD assessments by phase and lot</h3>
    <p class="table-title">FY2027 adopted budget: projected assessments</p>
    {table(["Phase", "Lot", "Per year"], cdd27, numeric_cols=(2,), note="Adopted budget, p. 14, checked Dec 22, 2026. N1 and 1B are projected on-roll totals ($398.48 O&M); Phase 1C is projected off-roll ($370.58 O&M). Confirm the parcel assessment and collection method; off-roll figures are not proof of a current tax-bill charge.")}
    <p class="table-title">FY2026, by product (developer information sheet)</p>
    {table(["Product", "Per year"], cdd26, numeric_cols=(1,), note="From the developer's HOA and CDD information sheet dated Dec 8, 2025; includes $402.29 operations and maintenance.")}
    <p class="note">{esc(F.CDD['builder_quotes'])} Bonds outstanding: {esc(F.CDD['bonds'])}. District manager: {esc(F.CDD['manager'])}.</p>
    <div class="grid grid-2 mt-3" style="align-items:start">
      <div>{lite_yt(cdd_video['id'], cdd_video['title'], cdd_video['duration'])}</div>
      <div>{callout("Florida law requires the CDD disclosure in bold type in your purchase contract (Fla. Stat. 190.048) and an HOA disclosure summary before you sign (Fla. Stat. 720.401), with a three-day right to cancel if it is missing. Read both; they are the most honest documents in the package.", "note", "The disclosures you will sign")}</div>
    </div>

    <div class="prose">{md(TAX_MD)}</div>
    <div class="prose">{md(ONE_TIME_MD)}</div>

    <h2 id="faq" style="margin-top:2em">Cost questions, answered</h2>
    {faq_html}
    {sources_list([
        ("Lake Flores CDD FY2027 adopted budget (assessment roll, p.14; via district documents)", F.CDD['site'] + "/documents", "FY2027"),
        ("Lake Flores CDD FY2026 adopted budget", F.CDD['site'] + "/_assets/documents/fy-2026/2026-LFCDD-budget.pdf", "2025"),
        ("Lake Flores CDD: about the district", F.CDD['site'] + "/about", "Sep 3, 2026"),
        ("2026 SeaFlower HOA and CDD information sheet", "https://online.flippingbook.com/view/1053165353/1/", "Dec 8, 2025"),
        ("David Weekley Homes: SeaFlower Classic Homes (HOA, CDD, tax rate)", "https://www.davidweekleyhomes.com/new-homes/fl/sarasota/bradenton/seaflower-classic-homes", "Dec 23, 2026 (HOA quote)"),
        ("David Weekley Homes: SeaFlower Bungalow Homes", "https://www.davidweekleyhomes.com/new-homes/fl/sarasota/bradenton/seaflower-bungalow-homes", "Dec 23, 2026 (HOA quote)"),
        ("SeaFlower HOA portal (ICON Management)", F.HOA['portal'], "Sep 3, 2026"),
        ("Florida DOR bulletin PTO 26-21: Amendment 3", "https://www.floridarevenue.com/property/Documents/PTO_BUL_26-21.pdf", "Jan 1, 2027"),
        ("Manatee County homestead and related exemption notice", "https://www.manateepao.gov/notice-rel-prop-tax-hx/", "Jan 1, 2027"),
        ("Florida Statutes 190.048 (CDD disclosure) and 720.401 (HOA disclosure)", "https://www.leg.state.fl.us/statutes/", "Sep 3, 2026"),
    ])}
  </div>
  <aside>{toc(toc_items)}{sidebar_cta("Want the real number for a specific lot?", "Send me the builder, plan and lot and I will build the full monthly picture, incentives included.", "Ask Trenton")}</aside>
</div></div></section>

<section class="section section--sm reveal"><div class="container">{cta_band(title="Negotiating the numbers is the whole game.", text="Base price, lot premium, closing-cost credit, rate buydown, design credit: each builder moves on different ones. I know which, and when. Free strategy call, no obligation.")}</div></section>
"""
    schema = [breadcrumb_schema([("Home", "/"), ("Costs & fees", "/costs/")]), faq_schema(FAQ),
              {"@type": "Article", "@id": SITE["domain"] + "/costs/#article", "headline": "What a SeaFlower home really costs per month: HOA, CDD, taxes and insurance",
               "author": {"@id": SITE["domain"] + "/#trenton"}, "publisher": {"@id": SITE["domain"] + "/#org"}, "datePublished": F.AS_OF_ISO, "dateModified": F.AS_OF_ISO,
               "mainEntityOfPage": SITE["domain"] + "/costs/", "about": {"@id": SITE["domain"] + "/#seaflower"}, "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".speakable"]}}]
    return [dict(
        path="/costs/", title="SeaFlower HOA Fees, Lake Flores CDD, Taxes and Insurance: The Real Monthly Cost",
        description="Compare SeaFlower's dated developer HOA estimates and David Weekley's $305.56 builder quote excluding amenity fees (Dec 23, 2026); the Lake Flores CDD runs about $1,475 to $4,605 a year by phase and lot width. Worked monthly examples, official CDD tables, tax and insurance examples.",
        body=body, schema=schema, priority="0.9", changefreq="monthly", type="article", published=F.AS_OF_ISO, modified=F.AS_OF_ISO,
    )]

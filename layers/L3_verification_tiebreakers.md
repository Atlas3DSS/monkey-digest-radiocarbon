# L3: How Archaeologists Catch Bad Dates and Break Plateaus

Radiocarbon dating does not grade its own homework. Calibration curves and
site chronologies are anchored and audited by independent physical clocks that
do not depend on `14C` decay assumptions.

## 1. Independent Physical Clocks Behind `IntCal20`

| Independent Clock | Physical Mechanism | Time Range Covered | Role in Verification |
|---|---|---|---|
| Dendrochronology (tree rings) | Annual growth-ring width matching across overlapping oak, pine, and kauri trunks | `0` to `~13,900 cal BP` | Year-by-year exact calendar anchor; detects solar spikes (Miyake events, e.g., 774/775 CE) and plateaus |
| Lake Suigetsu varves (Japan) | Annual paired light/dark lake-floor sediment layers with embedded terrestrial leaves | `~11,200` to `52,800 cal BP` | Pure terrestrial atmosphere record with zero marine reservoir offset (Bronk Ramsey et al. 2012) |
| U-Th speleothems & fossil corals | Uranium-234 to Thorium-230 radioactive decay (completely independent nuclear decay chain) | `~10,000` to `55,000+ cal BP` | Independent radiometric cross-check extending `IntCal20` to `55 ka` (Cheng et al. 2018; Reimer et al. 2020) |
| Volcanic tephra & historical inscriptions | Synchronous ashfall horizons and known calendar records | Site-specific | Exact shared time-plane across distant sites (`terminus post/ante quem`) |

## 2. Pretreatment and Chemistry Screens (Before Calibration)

A date is rejected or routed to reservoir calibration before any historical
claim is made if it fails laboratory screening:

1. **Bone collagen `C:N` atomic ratio (`2.9` to `3.6`, DeNiro 1985):** Ratios
   above `3.6` indicate added carbon from soil humics or preservatives; ratios
   below `2.9` indicate severe diagenesis.
2. **Collagen yield (`>= 1%` by weight):** Ultra-low yields amplify trace
   modern carbon contamination.
3. **Paired `delta13C` and `delta15N` isotopes:** Elevated `delta13C` (e.g.,
   `-13 per mil` vs terrestrial C3 `-21 per mil`) and elevated `delta15N` flag
   marine or freshwater protein intake so the lab applies `Marine20` plus local
   `Delta-R` rather than terrestrial `IntCal20`.
4. **Short-lived botanical identification:** Botanists identify charcoal under
   a microscope and select single-year seeds or outer twigs instead of inner
   heartwood.
5. **Harsh chemical cleanup near `30-50 ka`:** `ABOx-SC` for charcoal and
   ultrafiltration or single amino-acid hydroxyproline extraction for bone
   remove trace modern contaminants that survive basic acid-base washes.

## 3. Breaking the Hallstatt Plateau with Stratigraphy and Wiggle-Matching

Even when a sample is chemically spotless, a single date on the Hallstatt
plateau (`2450 +/- 25 BP`) leaves a `337 yr` calendar span (`751-414 BCE`).
Joining an independent physical ordering constraint collapses that ambiguity
strictly (`RC4` in `Atlas3DSS/radiocarbon-calibration-pvft`):

- **Stratigraphic ordering + layer anchor (`t_older > t_target > 2520 cal BP`):**
  When an older underlying stratum (`2580 +/- 25 BP`) lies below the plateau
  layer and an independently dated overlying horizon (such as a dendro-dated
  sealing beam at `2520 cal BP` / `571 BCE`) caps it, exact discrete Bayesian
  integration cuts the 95.4% HPD outer span from **`337 yr` down to `181 yr`**
  (**`-46.29%` contraction**) and active HPD years from **`293 yr` to `153 yr`**
  (**`-47.78%`**).
- **Tree-ring wiggle-matching (`known_ring_gap = 120` rings):**
  Measuring two rings on the same timber separated by an exact counted ring
  distance (`t_inner = t_outer + 120`, with inner ring `2580 +/- 25 BP` on the
  steep pre-plateau drop and outer ring `2450 +/- 25 BP` on the plateau) cuts
  active HPD years from **`293 yr` down to `72 yr`** (**`-75.43%`**) and outer
  span from **`337 yr` to `211 yr`** (**`-37.39%`**).
- **OxCal Agreement Index (`A`):** Both tiebreakers score `A = 103.05%` and
  `A = 114.56%`, well above the standard `60%` consistency gate (Bronk Ramsey
  2009). If a sample had been intrusive or biased by an unmodeled reservoir,
  its agreement index would drop below `60%` and trigger an explicit conflict
  flag instead of silently passing.

Next: [`L4_pvft_results.md`](./L4_pvft_results.md) presents the complete
hash-pinned quantitative table from `Atlas3DSS/radiocarbon-calibration-pvft`.

# L2: Where Carbon Dating Accuracy Actually Breaks

Radioactive decay of `14C` itself is governed by quantum nuclear physics and
does not drift with weather or soil chemistry. Every real-world failure of
radiocarbon dating comes from four physical or modeling failure modes, all
measured directly in [`Atlas3DSS/radiocarbon-calibration-pvft`](https://github.com/Atlas3DSS/radiocarbon-calibration-pvft).

## Failure Mode 1: Calibration Plateaus (`ker(Pi)`)

Calibration projects calendar time `t` onto expected radiocarbon age `mu(t)`.
Whenever atmospheric `14C` declines at roughly the same rate as radioactive
decay, `mu(t)` flattens out or wiggles back and forth. Different calendar
centuries then map to the exact same measured `14C` age (a non-injective
projection kernel `ker(Pi)`).

The sharpest historical example is the **Hallstatt plateau** (`~800-400 BCE`,
`~2750-2350 cal BP`). On `IntCal20`:

- A precise AMS date of `2450 +/- 25 BP` crosses the curve `5` times between
  `2200` and `2900 cal BP`.
- Its 95.4% Highest Posterior Density (HPD) splits into `4` separate calendar
  islands spanning **`337` calendar years** (`751 BCE` to `414 BCE`, `293`
  active calendar years).
- By contrast, an identical `+/- 25 BP` measurement on the steep drop just
  before the plateau (`2600 +/- 25 BP`) crosses the curve only `1` time and
  resolves to **`34` calendar years** (`9.91x` narrower).
- Even a seemingly routine date like `3100 +/- 25 BP` (`1428-1289 BCE`) has a
  minor `3`-crossing wiggle (`139 yr` outer span), which is why our frozen
  `S=0` test `RC1` honestly recorded a `2.4245x` ratio (`337 / 139`) rather
  than `>= 2.50x`.

**Key takeaway:** Running a single Hallstatt-era sample longer in an AMS
machine does not erase the `~337 yr` wall. The ambiguity lives in the past
atmosphere, not the instrument.

## Failure Mode 2: The `~50,000 yr` Contamination Cliff

After `~10` half-lives (`~57,300 yr`), less than `0.1%` of original `14C`
remains. At that level, microscopic traces of modern carbon (`F14C = 1.0`) from
groundwater, dust, or lab processing overwhelm the ancient signal.

Exact decay math (`RC2` in `radiocarbon-calibration-pvft`):

| True Sample Age | Modern Carbon Contamination | Apparent Libby CRA (`14C BP`) | Apparent Cambridge Age (`yr`) | Age Error |
|---|---:|---:|---:|---:|
| `60,000 yr` | `1.0%` (`f = 0.01`) | `36,451.77 BP` | `37,511.99 yr` | `-22,488.01 yr` |
| Infinite (dead carbon, e.g., coal) | `1.0%` (`f = 0.01`) | `36,993.33 BP` | `38,069.30 yr` | Collapses `inf -> ~38 ka` |
| Infinite (dead carbon) | `0.1%` (`f = 0.001`) | `55,490.00 BP` | `57,103.94 yr` | Hard ceiling near `~55 ka` |

This effect is drastically asymmetric: `1%` **dead** fossil carbon in a young
`2,000 yr` sample adds only **`+80.73 yr`** (`278.54x` smaller than the
`22,488.01 yr` collapse caused by `1%` modern carbon in a `60,000 yr` sample).
That `~279x` asymmetry is why `~50,000 yr` is the practical ceiling of routine
radiocarbon dating and why dinosaur bones (`> 65 million yr`) cannot be
carbon-dated.

## Failure Mode 3: Marine and Freshwater Reservoir Offsets

Not every organism draws carbon straight from the air:

- **Marine reservoir effect:** Deep ocean water stays out of contact with the
  atmosphere for centuries. Surface seawater averages `~400` to `600 yr` older
  in apparent `14C` age than the air above it, plus local coastal upwelling
  shifts (`Delta-R`).
- **Freshwater hardwater effect:** Lakes and rivers flowing over limestone
  dissolve ancient `14C`-free carbonate (`CaCO3`), making freshwater fish,
  shells, and aquatic plants appear hundreds to over `2,000 yr` older than they
  really are.

Calibrating an unscreened `+400 BP` marine sample from a true `3500 cal BP`
(`1551 BCE`) event directly on terrestrial `IntCal20` (`RC3`) shifts the
calibrated median to **`4052 cal BP` (`2103 BCE`)**, a **`+552` calendar year**
error that completely excludes the true year from the 95.4% HPD (`4149-3983 cal
BP`).

## Failure Mode 4: Old-Wood Inbuilt Age and Post-1850 Disturbances

- **Old wood:** The center (heartwood) of an oak or bristlecone pine stops
  exchanging carbon centuries before the tree is cut down or burned. Dating an
  unidentified piece of charcoal with `+250 BP` inbuilt age from a `3500 cal BP`
  event (`RC3`) pushes the calibrated median to **`3871 cal BP` (`1922 BCE`)**,
  a **`+371` calendar year** systematic error that again excludes the true year
  from the 95.4% HPD (`3968-3730 cal BP`).
- **Suess effect (post-1850) and Bomb Pulse (post-1950):** Burning `14C`-free
  coal and oil diluted atmospheric `14C` after 1850 (flattening post-1700
  dates), while above-ground nuclear tests nearly doubled `14C` by 1963. Modern
  post-1950 material requires dedicated Bomb Pulse curves (Hua et al. 2022),
  which actually achieve `+/- 1` to `2 yr` precision on recent forensic samples.

Next: [`L3_verification_tiebreakers.md`](./L3_verification_tiebreakers.md)
explains how archaeologists detect and resolve these failures with independent
physical clocks.

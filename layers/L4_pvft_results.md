# L4: Quantitative PVFT Table & SHA-256 Pins

Every numerical claim in this digest comes from the pre-registered (`S=0`),
zero-dependency Python verification suite in
[`Atlas3DSS/radiocarbon-calibration-pvft`](https://github.com/Atlas3DSS/radiocarbon-calibration-pvft),
executed directly against the pinned `IntCal20` calibration curve (Reimer et
al. 2020).

## Pinned Artifact SHA-256 Digests

| Artifact (`Atlas3DSS/radiocarbon-calibration-pvft`) | Protocol Role | SHA-256 |
|---|---|---|
| `evidence/intcal20.14c` | Official `IntCal20` Northern Hemisphere curve (`9,501` knots, `0-55,000 cal BP`, `Maarten14C/IntCal` commit `a74f05b82d152646c544f91e85e5aca8f1345940`, HTTP `200`) | `974a66649f2ac8a53e6c99e256b019ac6982f999b12dcf7193162d4c1c09168e` |
| `evidence/PREREG_RADIOCARBON_CALIBRATION_PVFT_01.json` | Frozen `S=0` preregistration (`chmod 0444` before execution) | `1bed83c5a4f811e8ac390bde109d9759988eb39cfe1e1647ec8818a74645f3c1` |
| `evidence/pvft_radiocarbon_calibration_01_results.json` | Frozen `S=0` Run 01 output (`3/4 PASS`, `1` honest gate fail) | `ed04e35c041f6a90d6f25d9057c046d478bb64ac15eb849c5295e8f886840417` |
| `evidence/posthoc_intcal20_slope_sensitivity.json` | Explicitly post-hoc slope diagnostic (`POSTHOC_DIAGNOSTIC_NOT_PREREGISTERED`) | `c4349f5402d6475bdff405d9c946711689b948800b18091e93d6fdfc39c2ae7b` |

## Pre-Registered `S=0` Gate Verdicts (`RC1` through `RC4`)

| Gate ID | Measured Inputs | Pre-Registered Pass Threshold | Measured Result | Verdict |
|---|---|---|---|---|
| `RC1_hallstatt_plateau_non_injectivity` | Hallstatt `2450 +/- 25 BP` vs comparator `3100 +/- 25 BP` on `IntCal20` | Outer 95.4% HPD span ratio `>= 2.50x` and plateau span `>= 250 yr` | Plateau `337 yr` (`751-414 BCE`, `293` active yr, `4` islands, `5` crossings) vs comparator `139 yr` (`1428-1289 BCE`, `140` active yr, `1` island, `3` crossings); ratio **`2.4245x`** | **FAIL** (`-0.0755x` below `2.50x`) |
| `RC2_modern_contamination_ceiling` | `60,000 yr` + `1%` modern; `inf` + `1%` modern; `inf` + `0.1%` modern; `2,000 yr` + `1%` dead | `60 ka + 1%` in `[35.5, 38.5] ka BP`, `inf + 1%` in `[36.5, 38.5] ka BP`, `inf + 0.1%` in `[54.5, 56.5] ka BP`, asymmetry `>= 200x` | `60 ka + 1%`: `36,451.77 BP` Libby / `37,511.99 yr` Cambridge (collapse `22,488.01 yr`); `inf + 1%`: `36,993.33 BP` / `38,069.30 yr`; `inf + 0.1%`: `55,490.00 BP` / `57,103.94 yr`; `2 ka + 1%` dead: `+80.73 yr`; asymmetry **`278.54x`** | **PASS** |
| `RC3_reservoir_and_old_wood_bias` | True event `3500 cal BP` (`1551 BCE`, `IntCal20 = 3322.0 BP`): control (`0 BP`), marine (`+400 BP`), old-wood (`+250 BP`), `sigma = 25 BP` | Control contains truth (`<= 40 yr` bias, QC pass); marine bias `>= 350 cal yr` & excludes truth; old-wood bias `>= 200 cal yr` & excludes truth; QC rejects both | Control median `3528 cal BP` (`+28 yr`, HPD `3619-3460 cal BP`, truth included, QC pass); marine median `4052 cal BP` (**`+552 cal yr`**, HPD `4149-3983`, truth excluded, QC fail); old-wood median `3871 cal BP` (**`+371 cal yr`**, HPD `3968-3730`, truth excluded, QC fail) | **PASS** |
| `RC4_stratigraphic_tiebreaker_recovery` | Target `2450 +/- 25 BP`, older stratum `2580 +/- 25 BP`, anchor `2520 cal BP` (`571 BCE`); companion `120`-ring wiggle-match | Stratigraphic outer HPD contraction `>= 30%`, OxCal `A >= 60%`, wiggle-match contraction `>= 30%` | Stratigraphic anchor: outer span `337 -> 181 yr` (**`-46.29%`**), active HPD `293 -> 153 yr` (**`-47.78%`**), `A = 103.05%`; 120-ring wiggle-match: outer span `337 -> 211 yr` (**`-37.39%`**), active HPD `293 -> 72 yr` (**`-75.43%`**), `A = 114.56%` | **PASS** |

## Post-Hoc Diagnosis of the `RC1` Miss (Explicitly Non-Preregistered)

Because `PREREG_RADIOCARBON_CALIBRATION_PVFT_01.json` was frozen before running
the curve, we preserved `RC1 = FAIL` (`2.4245x` vs `2.50x`) without altering
the preregistration. The post-hoc diagnostic
(`evidence/posthoc_intcal20_slope_sensitivity.json`) shows why `3100 BP` gave
`139 yr`: `IntCal20` around `3100 BP` has `3` local level crossings rather than
a single monotonic drop.

| Comparator (`+/- 25 BP`) | 95.4% HPD Outer Span | Local Level Crossings | Plateau Ratio (`337 yr / Comparator`) |
|---|---:|---:|---:|
| `2600 +/- 25 BP` (pre-Hallstatt steep drop) | `34 yr` | `1` | **`9.9118x`** |
| `4000 +/- 25 BP` | `105 yr` | `3` | **`3.2095x`** |
| `1800 +/- 25 BP` | `127 yr` | `1` | **`2.6535x`** |
| `3100 +/- 25 BP` (frozen `RC1` Run 01 comparator) | `139 yr` | `3` | `2.4245x` |

Next: [`L5_primary_proofs.md`](./L5_primary_proofs.md) lists primary peer-reviewed
citations, explicit epistemic boundaries (`What We Cannot Say`), and links to
the companion repositories.

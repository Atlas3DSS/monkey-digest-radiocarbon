# L1: The Full Process Step-by-Step

Carbon dating is not a single measurement. It is a nine-step physical and
statistical chain linking cosmic-ray nuclear physics to independently dated
tree rings, lake sediments, and cave formations.

## Step 1: Cosmic Rays Create Carbon-14 in the Upper Atmosphere

High-energy cosmic rays hit the upper atmosphere and produce secondary
neutrons. When a thermal neutron collides with an ordinary nitrogen-14 atom, it
knocks out a proton and creates radioactive carbon-14:

```text
14N + n -> 14C + p
```

Fresh `14C` oxidizes rapidly into radioactive carbon dioxide (`14CO2`) and
mixes throughout the atmosphere alongside stable `12CO2` (`~98.9%`) and
`13CO2` (`~1.1%`). Only about one in a trillion (`~10^-12`) modern atmospheric
carbon atoms is `14C`.

## Step 2: Living Organisms Take In Carbon-14

Plants absorb `12CO2`, `13CO2`, and `14CO2` during photosynthesis. Animals eat
plants (or other animals), so every living terrestrial organism maintains
roughly the same `14C/12C` ratio as the atmosphere around it.

## Step 3: Death Stops the Clock From Resetting

When a plant, animal, or single tree ring stops growing and exchanging carbon
with the environment, no new `14C` enters the tissue. Existing `14C` decays by
beta emission back into stable nitrogen-14:

```text
14C -> 14N + e- + anti-nu_e
```

Half of the `14C` decays every `5730 +/- 40 yr` (the physical Cambridge
half-life, Godwin 1962). By international reporting convention (Stuiver and
Polach 1977), laboratories calculate conventional radiocarbon ages using the
original Libby half-life (`5568 +/- 30 yr`, mean life `8033 yr`) referenced to
CE `1950` (`BP` = Before Present). The `~2.91%` difference between `5568` and
`5730 yr` is removed automatically in Step 8 because the calibration curves are
plotted in the exact same Libby `14C BP` scale.

## Step 4: Field Context and Sample Selection

Before a lab touches anything, archaeologists select material whose biological
death closely matches the event of interest:

- **Preferred:** single-year charred seeds, twigs with bark, articulated bone,
  or outer sapwood rings.
- **High risk:** inner heartwood charcoal from long-lived trees (which can be
  centuries older than the fire), bulk soil sediment, or unscreened marine
  shell.

## Step 5: Chemical Pretreatment and Quality Control

Buried samples absorb soil humic acids, rootlets, groundwater carbonates, and
sometimes museum glues. Labs strip foreign carbon before measurement:

- **Charcoal and wood:** Acid-Base-Acid (`ABA`) washes remove carbonates and
  humics; for very old Pleistocene charcoal (`30-50 ka`), Acid-Base-Oxidation
  with stepped combustion (`ABOx-SC`, Bird et al. 1999) removes stubborn trace
  modern carbon.
- **Bone:** Labs extract purified collagen gelatin and pass it through a
  `>30 kDa` molecular ultrafilter (or isolate the single amino acid
  hydroxyproline) to discard degraded fragments.
- **Chemistry gates:** Bone collagen is checked for atomic `C:N` ratio between
  `2.9` and `3.6` (DeNiro 1985), collagen yield `>= 1%` by weight, and stable
  isotopes (`delta13C`, `delta15N`) to spot marine or freshwater diet.

## Step 6: Counting Carbon-14 Atoms with AMS

Early labs (Libby 1952) waited for beta-decay clicks in gas proportional or
liquid scintillation counters, requiring `0.5 g` to `10 g` of pure carbon.
Modern labs use Accelerator Mass Spectrometry (AMS, Nelson et al. 1977; Bennett
et al. 1977):

1. The purified sample is burned to `CO2` and reduced to a tiny graphite target
   (`0.5` to `2 mg` of carbon, about the mass of a single wheat grain).
2. Cesium ions sputter negative carbon ions (`C-`) off the target. Nitrogen-14
   cannot form a stable negative ion (`14N-` falls apart immediately), removing
   the main mass-14 interferent before acceleration.
3. A tandem electrostatic accelerator strips electrons to `C3+` or `C4+`,
   shattering molecular look-alikes (`13CH`, `12CH2`).
4. Magnets and electrostatic analyzers separate masses `12`, `13`, and `14`,
   counting `14C` atoms directly in minutes instead of waiting days for decays.

## Step 7: Isotopic Fractionation Correction (`delta13C`)

Plants and shells slightly prefer lighter `12C` over heavier `13C` and `14C`.
Because C3 plants sit near `delta13C = -25 per mil`, C4 crops like maize sit
near `-12 per mil`, and marine shells sit near `0 per mil`, labs normalize
every measurement to `-25 per mil` (Stuiver and Polach 1977). Skipping this
step biases a maize kernel by `~200 yr` and a marine shell by `~400 yr`.

## Step 8: Calibration Against `IntCal20` / `SHCal20` / `Marine20`

Solar cycles, Earth's magnetic field strength, and deep-ocean circulation
change atmospheric `14C` production over time. A conventional radiocarbon age
(`14C BP`) is therefore projected onto calendar years (`cal BP` or `BCE/CE`)
using empirical calibration curves built from independent clocks:

- **0 to ~13,900 cal BP:** Continuous annual tree-ring sequences
  (dendrochronology).
- **~13,900 to 55,000 cal BP:** Annually laminated Lake Suigetsu varves
  (Japan), uranium-thorium (`U-Th`) dated cave speleothems (e.g., Hulu Cave),
  and `U-Th` dated fossil corals (`IntCal20`, Reimer et al. 2020; `SHCal20`,
  Hogg et al. 2020; `Marine20`, Heaton et al. 2020).

## Step 9: Bayesian Stratigraphic Modeling

When multiple samples come from stacked excavation layers or a counted sequence
of tree rings, Bayesian chronological software (such as OxCal, Bronk Ramsey
2009) combines the radiocarbon likelihoods with physical ordering rules
(`t_older > t_younger`) and computes agreement indices to flag dates that
contradict the physical sequence.

Next: [`L2_failure_modes.md`](./L2_failure_modes.md) details the four concrete
mechanisms that break radiocarbon accuracy.

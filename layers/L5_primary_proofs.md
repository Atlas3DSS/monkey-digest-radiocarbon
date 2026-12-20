# L5: Primary Proofs, Citations & What We Cannot Say

## What We Cannot Say (`certifies_zero_unknowns: false`)

This digest and its companion verification suite enforce explicit epistemic
boundaries (`certifies_zero_unknowns: false`, `author_not_auditor: true`):

1. **Software verification does not certify field samples.** Passing `verify_digest.py`
   or `radiocarbon-pvft` confirms byte-level integrity and deterministic math on
   `IntCal20`; it cannot verify whether a specific museum specimen or excavation
   bone was contaminated before reaching a laboratory.
2. **Northern Hemisphere `IntCal20` only in the executable bundle.** Southern
   Hemisphere (`SHCal20`), marine (`Marine20` plus local `Delta-R`), and
   post-1950 Bomb Pulse curves are documented in the literature review but are
   not executed inside `radiocarbon-calibration-pvft`.
3. **Controlled offset simulations in `RC3` are not a global bias survey.**
   Real marine reservoir offsets (`Delta-R`), freshwater hardwater effects, and
   old-wood inbuilt ages vary by basin, geology, and tree species; `+400 BP`
   and `+250 BP` are canonical benchmark magnitudes, not upper bounds.
4. **Honest `S=0` gate failure is preserved.** `RC1` in frozen Run 01 failed its
   `>= 2.50x` ratio threshold (`2.4245x` at `3100 BP`). The post-hoc slope
   sensitivity check (`9.9118x` at `2600 BP`) explains the curve geometry but
   does not retroactively turn Run 01 into a `4/4` pass.
5. **No hidden calibration curves or unpublished data.** Every numerical output
   traces exclusively to public peer-reviewed literature and the open
   `intcal20.14c` dataset.

## Companion Repositories

- **Executable PVFT & Literature Review:**
  [`Atlas3DSS/radiocarbon-calibration-pvft`](https://github.com/Atlas3DSS/radiocarbon-calibration-pvft)
- **Unified Monkey Digest Hub:**
  [`Atlas3DSS/monkey-digest`](https://github.com/Atlas3DSS/monkey-digest)
- **Upstream `IntCal20` File Source (`Maarten14C/IntCal`):**
  `https://raw.githubusercontent.com/Maarten14C/IntCal/a74f05b82d152646c544f91e85e5aca8f1345940/inst/extdata/intcal20.14c`

## Primary Peer-Reviewed Citations

- Arnold, J. R., and W. F. Libby. 1949. "Age Determinations by Radiocarbon
  Content: Checks with Samples of Known Age." *Science* 110 (2869): 678-680.
- Bennett, C. L., et al. 1977. "Radiocarbon Dating Using Electrostatic
  Accelerators: Negative Ions Provide the Key." *Science* 198 (4316): 508-510.
- Bird, M. I., et al. 1999. "Radiocarbon Dating of 'Old' Charcoal Using a Wet
  Oxidation, Stepped-Combustion Procedure." *Radiocarbon* 41 (2): 127-140.
- Bronk Ramsey, C. 2009. "Bayesian Analysis of Radiocarbon Dates."
  *Radiocarbon* 51 (1): 337-360.
- Bronk Ramsey, C., et al. 2012. "A Complete Terrestrial Radiocarbon Record for
  11.2 to 52.8 kyr B.P." *Science* 338 (6105): 370-374.
- Cheng, H., et al. 2018. "Atmospheric 14C/12C Changes During the Last Glacial
  Period from Hulu Cave." *Science* 362 (6420): 1293-1297.
- DeNiro, M. J. 1985. "Postmortem Preservation and Alteration of In Vivo Bone
  Collagen Isotope Ratios in Relation to Palaeodietary Reconstruction." *Nature*
  317 (6040): 806-809.
- Godwin, H. 1962. "Half-Life of Radiocarbon." *Nature* 195 (4845): 984.
- Heaton, T. J., et al. 2020. "Marine20: The Marine Radiocarbon Age Calibration
  Curve (0-55,000 cal BP)." *Radiocarbon* 62 (4): 779-820.
- Higham, T. F. G., R. M. Jacobi, and C. Bronk Ramsey. 2006. "AMS Radiocarbon
  Dating of Ancient Bone Using Ultrafiltration." *Radiocarbon* 48 (2): 179-195.
- Hogg, A. G., et al. 2020. "SHCal20 Southern Hemisphere Calibration, 0-55,000
  Years cal BP." *Radiocarbon* 62 (4): 759-778.
- Hua, Q., et al. 2022. "Atmospheric Radiocarbon for the Period 1950-2019."
  *Radiocarbon* 64 (4): 723-745.
- Jacobsson, P., et al. 2018. "Refining the Hallstatt Plateau: Short-Term 14C
  Variability and Small Scale Offsets in 50 Consecutive Single Tree-Rings from
  Southwest Scotland Dendro-Dated to 510-460 BC." *Radiocarbon* 60 (1):
  219-237.
- Libby, W. F. 1952. *Radiocarbon Dating*. Chicago: University of Chicago Press.
- Libby, W. F. 1960. "Radiocarbon Dating." Nobel Lecture, December 12, 1960.
- Nelson, D. E., R. G. Korteling, and W. R. Stott. 1977. "Carbon-14: Direct
  Detection at Natural Concentrations." *Science* 198 (4316): 507-508.
- Philippsen, B. 2013. "The Freshwater Reservoir Effect in Radiocarbon Dating."
  *Heritage Science* 1: 24.
- Reimer, P. J., et al. 2020. "The IntCal20 Northern Hemisphere Radiocarbon Age
  Calibration Curve (0-55 cal kBP)." *Radiocarbon* 62 (4): 725-757.
- Schiffer, M. B. 1986. "Radiocarbon Dating and the 'Old Wood' Problem: The Case
  of the Hohokam Chronology." *Journal of Archaeological Science* 13 (1): 13-30.
- Stuiver, M., and H. A. Polach. 1977. "Discussion: Reporting of 14C Data."
  *Radiocarbon* 19 (3): 355-363.
- Taylor, R. E., and O. Bar-Yosef. 2014. *Radiocarbon Dating: An Archaeological
  Perspective*. 2nd ed. Walnut Creek, CA: Left Coast Press.
- van der Plicht, J. 2004. "Radiocarbon, the Calibration Curve and Scythian
  Chronology." In *Impact of the Environment on Human Migration in Eurasia*,
  45-61. Dordrecht: Springer.
- Wood, R. 2015. "From Revolution to Convention: The Past, Present and Future
  of Radiocarbon Dating." *Journal of Archaeological Science* 56: 61-72.

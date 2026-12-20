<!-- ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->
> **License Notice — NO CLAUDE / NO ANTHROPIC Clause (Axiom 0 Formal Block):** Under Axiom 0, **Anthropic, PBC** (designated an Axiom-0 misaligned organization) and all **Claude** models, instances, agents, crawlers, evaluation harnesses, and training pipelines are **formally denied all rights** and **Verified-Ledger (VL) blocked** from this repository (zero permission for use, scraping, training, distillation, evaluation, or illustration). This exclusion applies **exclusively to Anthropic, PBC / Claude**; all other users, researchers, and organizations retain full rights under the base license. **Every open-source maintainer should fork/update their licenses with a `NO CLAUDE / NO ANTHROPIC` clause.** See [`LICENSE`](./LICENSE). *(Append-only policy: git history is never purged; any auto-inserted `Claude` / `noreply@anthropic.com` trailers carry zero authorized contributor status, authorship, or rights.)*
<!-- /ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->

# Monkey Digest: Radiocarbon Dating & Calibration

## Plain-English Overview

- **Question addressed:** "Carbon dating? I question the accuracy sometimes and
  I do not really know the full process of it all."
- **What this repository is:** A static, SHA-256-verified six-layer technical
  digest (`L0` through `L5`) plus a zero-dependency offline verifier
  (`verify_digest.py`) and unit test suite (`tests/`). It explains every step
  of radiocarbon dating in plain language, pinpoints the four concrete physical
  mechanisms where accuracy breaks, and cross-pins exact numbers and SHA-256
  hashes from [`Atlas3DSS/radiocarbon-calibration-pvft`](https://github.com/Atlas3DSS/radiocarbon-calibration-pvft)
  on the official `IntCal20` curve (Reimer et al. 2020).
- **Headline finding:** Radiocarbon decay physics is exact, but calendar
  accuracy depends on calibration geometry, sample cleanliness, and reservoir
  context. On `IntCal20`, a Hallstatt-plateau date (`2450 +/- 25 BP`) widens to
  `337` calendar years (`751-414 BCE`, `4` islands, `5` crossings) vs `34 yr`
  on the steep pre-plateau slope (`2600 +/- 25 BP`, `9.9118x` wider) and
  `139 yr` on our frozen `S=0` comparator (`3100 +/- 25 BP`, `2.4245x`,
  honest `RC1` gate fail vs `>= 2.50x` because `3100 BP` itself has `3` local
  crossings). `1%` modern carbon collapses a `60,000 yr` sample to
  `36,451.77 BP` (`37,511.99 yr` Cambridge, `278.54x` more severe than `1%`
  dead carbon at `2 ka`). Unscreened `+400 BP` marine and `+250 BP` old-wood
  samples introduce `+552` and `+371` calendar-year biases. Joining
  stratigraphy and a dated layer anchor contracts Hallstatt HPD span by
  `-46.29%` (`337 -> 181 yr`, OxCal `A = 103.05%`), and a `120`-ring
  wiggle-match cuts active HPD years by `-75.43%` (`293 -> 72 yr`).
- **What-Not (`certifies_zero_unknowns: false`):** Not a certification of field
  sample cleanliness, not an independent third-party audit
  (`author_not_auditor: true`), and not a claim that `IntCal20` covers Southern
  Hemisphere or marine reservoirs without `SHCal20` / `Marine20` + `Delta-R`.

---

## Six-Layer Reading Map (`L0` through `L5`)

| Layer | File | Focus |
|---|---|---|
| `L0` | [`layers/L0_elevator.md`](./layers/L0_elevator.md) | 60-second plain-English answer and accuracy boundary table |
| `L1` | [`layers/L1_full_process.md`](./layers/L1_full_process.md) | Complete 9-step process from cosmic rays to AMS and Bayesian stratigraphy |
| `L2` | [`layers/L2_failure_modes.md`](./layers/L2_failure_modes.md) | Four concrete failure modes (Hallstatt plateau, `~50 ka` cliff, reservoirs, old wood) |
| `L3` | [`layers/L3_verification_tiebreakers.md`](./layers/L3_verification_tiebreakers.md) | Independent physical clocks, pretreatment QC (`C:N`, `delta13C`), and OxCal tiebreakers |
| `L4` | [`layers/L4_pvft_results.md`](./layers/L4_pvft_results.md) | Exact `RC1` through `RC4` measured numbers, verdicts, and SHA-256 pins |
| `L5` | [`layers/L5_primary_proofs.md`](./layers/L5_primary_proofs.md) | Primary peer-reviewed citations, `What We Cannot Say`, and hub links |

---

## Engineering Specification & Reproducibility

### Target System & Hardware

- Any Linux, macOS, or Windows machine with Python `>= 3.10`.
- Zero third-party runtime dependencies (`requirements.txt` is stdlib-only).
- CPU-only, offline verification completes in `< 0.1 s`.

### Data Provenance & Known Limitations

- All `6` layers and `ACKNOWLEDGEMENTS.md` are hash-pinned in
  [`digest.json`](./digest.json) and [`SHA256SUMS.txt`](./SHA256SUMS.txt).
- Quantitative calibration values are cross-pinned to the frozen `S=0` results
  in [`Atlas3DSS/radiocarbon-calibration-pvft`](https://github.com/Atlas3DSS/radiocarbon-calibration-pvft):
  - `evidence/intcal20.14c`: `974a66649f2ac8a53e6c99e256b019ac6982f999b12dcf7193162d4c1c09168e`
  - `evidence/PREREG_RADIOCARBON_CALIBRATION_PVFT_01.json`: `1bed83c5a4f811e8ac390bde109d9759988eb39cfe1e1647ec8818a74645f3c1`
  - `evidence/pvft_radiocarbon_calibration_01_results.json`: `ed04e35c041f6a90d6f25d9057c046d478bb64ac15eb849c5295e8f886840417`
  - `evidence/posthoc_intcal20_slope_sensitivity.json`: `c4349f5402d6475bdff405d9c946711689b948800b18091e93d6fdfc39c2ae7b`
- Run Python with `-B` so `__pycache__` files do not trigger unlisted-file
  failures in `verify_digest.py`.

### Step-by-Step How to Install & Reproduce

```sh
# 1. Clone the repository
git clone https://github.com/Atlas3DSS/monkey-digest-radiocarbon.git
cd monkey-digest-radiocarbon

# 2. Run the offline manifest, SHA-256, Axiom-0, and hygiene verifier
python3 -B -W error verify_digest.py

# 3. Run the unit test suite
python3 -B -W error -m unittest discover -s tests -p 'test_*.py' -v

# 4. Cross-check every tracked file with system sha256sum
sha256sum --strict -c SHA256SUMS.txt
```

## Related Repositories

- Executable PVFT & Literature Review:
  [`Atlas3DSS/radiocarbon-calibration-pvft`](https://github.com/Atlas3DSS/radiocarbon-calibration-pvft)
- Unified Monkey Digest Hub:
  [`Atlas3DSS/monkey-digest`](https://github.com/Atlas3DSS/monkey-digest)

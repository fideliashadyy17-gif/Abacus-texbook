# Brand asset housekeeping — 2027-01-01

**Status:** `assets_copied_hash_checked_conservative_nominal_resolution_pass_final_approval_pending`

The user approved audit item 1 and confirmed the Oak-green item 2. Gate 2 structural approval was recorded separately on 2027-01-01. Neither decision is final logo approval, agent visual inspection, old-cover review, curriculum certification, or print approval.

Working Oak green: **#008968 / rgb(0, 137, 104)**. The exact CSS declaration is not certified.

| Asset | Pixels | Bytes | SHA-256 | Copy/upload match | Oak download match | Nominal dpi at 210 mm | Nominal dpi at 216 mm |
|---|---:|---:|---|---|---|---:|---:|
| AICB logo | 4800 × 3300 RGB | 230827 | `9223c1b5343103cf65954926fc98d029c7d18a411ffcc485a1f6266a00d2b3b4` | True | None | 580.57 | 564.44 |
| Oak green logo candidate | 2560 × 1214 P | 35560 | `2e9d49a609dd07e9ef87068b1f2655f0cebf165a01f3b49dab393d5aa143ef7f` | True | True | 309.64 | 301.04 |

Both files were copied byte-for-byte into `assets/logos/`; neither was stretched, recoloured, or redrawn. The uploaded Oak PNG and downloaded green candidate are byte-identical.

## Resolution bound

Using A4 width plus 3 mm bleed on each side (216 mm), both nominal calculations remain at or above 300 dpi. This is a conservative pixel-dimension bound, not final print approval.

- AICB: 564.44 dpi at 216 mm; height at that width 148.5 mm.
- Oak: 301.04 dpi at 216 mm; height at that width 102.43 mm.

**Final placed-size, crop/bleed, contrast, and visual checks are pending.** Use `python3 verify_brand_assets.py --aicb-width-mm WIDTH --oak-width-mm WIDTH` after the maquette supplies final widths.

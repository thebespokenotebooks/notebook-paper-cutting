# Geometric cutting yields for notebook leaves and the limits of a quarter-sheet layout

**Creator**  苍南县晶达工艺品有限公司  
**Version**  1.0.0  
**Manufacturer website**  [https://thebespokenotebooks.com/](https://thebespokenotebooks.com/)

This study compares uniform grids, a single partition and unrestricted rectangular guillotine cuts for notebook leaves. The design covers 12,411 trims, five stock sizes and three experimental guard widths. Of 368,700 adjacent comparisons, 58,271 lost at least one blank. A separate factory planning check contrasts two widths under a fixed eight-position quarter-sheet arrangement. The geometric model and the planner have different constraints and output units.

The manufacturer developed the planning algorithm and uses it in its factory. The planning component uses constructed specifications evaluated on 20 December 2026 UTC with one fixed industrial notebook planning application. Interior paper is uncoated 80 g/m², one colour on each side. NORMAL permits interchangeable leaves. MULTI tracks distinct leaf identities. A leaf includes both faces. These are computational results. No customer transactions, physical production measurements, commercial rates or proprietary planner code are included.

## Study design and files

**geometry.csv** has one row per stock format and guard. Source-sheet dimensions follow [CY/T 200–2019, Table 1](https://www.nppa.gov.cn/xxgk/fdzdgknr/hybz/202210/P020221004608939949819.pdf#page=9). For integer width w from 90 through 190 mm, height h runs from max(w,130) through 270 mm. Add twice the guard to each dimension. Mixed 90-degree rotations and full cuts across the current rectangle are allowed, with no kerf, grain or stage limit. A grid has a single orientation. A single partition allows two grids. The area bound is the floor of stock area divided by guarded blank area. Increase only one trim dimension by 1 mm, retaining both endpoints in the domain.

**fit.csv** contrasts the 889 × 1194 mm whole-sheet benchmark with a separate eight-position casebound quarter-sheet option at 208 mm trim height. The factory fit flag uses the registered cut size and planner-specific imposition dimensions, without adding the experimental guard. Each width covers 100, 300, 500 and 1000 books, 72, 80, 88, 96, 100, 113, 120 and 194 leaves, and both modes. Count a setting once if at least one segment selects this route.

The script independently reconstructs the geometric groups using bounding boxes by piece count. Allow time for this calculation. It checks the consistency of the two fit rows. The footprint rules and route choices cannot be rerun from the grouped data.

## Integrity and checks

Extract this archive. Run python -I -B verify.py from this directory with Python 3.10 or later. No network connection, third-party code or account is needed. The program verifies file hashes, runs checks and prints its findings without writing new data. SHA256SUMS.txt covers all other files in the ZIP. It detects changes and does not authenticate authorship. fields.csv defines the analytical columns. Both analytical tables are UTF-8 CSV files with headers, decimal points and no missing cells.

## Interpretive limits and related studies

Grouped release. The observations describe this design and cannot estimate market incidence, realized waste, savings in currency or manufacturing feasibility. The 128 casebound planning settings also form a subset of a broader internal trim comparison. The 64 settings with distinct content overlap an internal study of form allocation. They should be counted only once in any combined analysis.

The companion papers in Chinese and English describe one study. Cite the dataset and version using the repository record, with the table name and group used.

## Rights and attribution

Copyright © 2026 苍南县晶达工艺品有限公司.

- The original dataset (geometry.csv, fit.csv), field dictionary (fields.csv), README and the two accompanying papers with their original figures are licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) (CC BY 4.0). Credit the creator, link to the license and indicate changes. Cite the Zenodo version DOI when available.
- The verification program verify.py is licensed under the MIT License. The full software license appears in LICENSE-MIT.txt.
- Third-party references and proprietary planning software are outside these grants.

## AI assistance

The manufacturer supplied the operational question, factory context and planning environment. OpenAI Codex (GPT-6) assisted with experimental design, programming, automated execution, numerical checks, literature retrieval, analysis, figures, drafting and translation. Results derive from recorded planning responses and deterministic calculations. No AI system is credited as a creator.

The creator confirmed its review of the calculations, figures and interpretations and accepts responsibility for this release.

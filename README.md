# How a 1 mm change affects notebook cutting yield

Increasing a notebook leaf from **142 to 143 mm** at a fixed height of 208 mm reduced the geometric yield from **34 to 32 blanks** on an 889 × 1194 mm sheet under the study conditions. The same change also removed one eight-position printing option in a separate factory planning check.

**Dataset v1.0.0** · [DOI 10.5281/zenodo.25471837](https://doi.org/10.5281/zenodo.25471837) · [Field dictionary](./release/fields.csv)

**苍南县晶达工艺品有限公司** (Cangnan County Jingda Arts & Crafts Co., Ltd.) conducted the study in Cangnan, Wenzhou, China. [The Bespoke Notebooks](https://thebespokenotebooks.com/) is the company’s custom notebook brand.

## Where the extra millimetre matters

![Two layouts on 889 by 1194 mm stock. A 142 mm trim fits 30 blanks plus four turned by 90 degrees. A 143 mm trim fits 32 rotated blanks.](./images/one-millimetre.png)

| Finished leaf | Guarded blank | Maximum per whole sheet | Eight positions fit the specified quarter sheet | Plans selecting that route |
| --- | --- | ---: | --- | ---: |
| 142 × 208 mm | 144 × 210 mm | 34 | Yes | 36 of 64 |
| 143 × 208 mm | 145 × 210 mm | 32 | No | 0 of 64 |

The last two columns come from the factory planner. They use its own process clearances. The 1 mm experimental guard applies only to the whole-sheet calculation.

**Why two blanks disappear.** With a 1 mm guard on each edge, five rows of six blanks leave room for a row of four rotated blanks. The rows use exactly 5 × 210 + 144 = 1,194 mm. At 143 mm trim width, the same construction needs 1,195 mm. Eight rows of four rotated blanks fit instead. The verifier checks that no other allowed layout exceeds 32.

For a demand of 48,000 leaves, the geometric counts imply 1,412 versus 1,500 parent sheets after rounding up, an increase of 88 sheets (6.23%) before production allowances. This example does not predict a change in the quoted price.

## What is in the data?

| Quantity | Count | Meaning |
| --- | ---: | --- |
| Model settings | 186,165 | 12,411 trimmed sizes × 5 parent sizes × 3 guards |
| Adjacent comparisons | 368,700 | One dimension increases by 1 mm |
| Lower cutting yield | 58,271 | 15.80% of the comparisons lost at least one blank |
| Yield down by at least 10% | 3,136 | A subset of the 58,271 decreases |

Here, **yield means the number of whole blanks**. The 10% threshold is measured against the starting piece count. An area-utilization change requires a separate calculation.

| File | Rows | Unit |
| --- | ---: | --- |
| [geometry.csv](./release/geometry.csv) | 15 | One parent size and guard combination |
| [fit.csv](./release/fit.csv) | 2 | One trim width and its separate planning check |
| [fields.csv](./release/fields.csv) | 17 | One column definition from the two analytical tables |

For each of five parent sizes, trim width ranges from 90 to 190 mm and height from the larger of width and 130 mm through 270 mm, inclusive, in whole millimetres. The 12,411 trims use guards of 0, 1 and 2 mm on each edge. The sheet dimensions come from [CY/T 200–2019, Table 1](https://www.nppa.gov.cn/xxgk/fdzdgknr/hybz/202210/P020221004608939949819.pdf#page=9). The guards are experimental settings.

A guillotine cut crosses the entire current rectangle. The model permits repeated cuts in both directions and 90° rotations, with zero kerf. Each adjacent comparison increases exactly one trim dimension by 1 mm and holds the parent size and guard fixed. Both endpoints must remain inside the grid.

The manufacturer uses its own production planning algorithm. Each width was tested at four quantities (100, 300, 500 and 1,000 books), eight leaf counts (72, 80, 88, 96, 100, 113, 120 and 194) and two content modes (interchangeable or distinct). The test book was casebound, with 80 g/m² uncoated interior stock printed in one colour on both faces. Count a plan once if any segment chose the route.

The design gives each setting equal weight. Adjacent comparisons share endpoints. The results cannot estimate order frequencies, finished prices, actual scrap or accepted factory output. Paper grain, additional trimming, gripper clearances and folding requirements can constrain a real job.

The [illustrated cutting example](https://thebespokenotebooks.com/research/notebook-paper-cutting.html) shows why the last row no longer fits at 143 mm and lets you compare sheet counts for three quantities.

## Reproduce the calculations

Run from the repository root using Python 3.10 or later. The verification program uses only the standard library and works offline.

```sh
python -I -B release/verify.py
```

The program checks the original file hashes, recomputes the geometric groups by combining bounding rectangles, and checks the consistency of the two factory summary rows. A successful run ends with `Checks passed.` The proprietary planner and individual responses are excluded, so the route selections cannot be reconstructed. Keep the seven files in `release/` together and preserve their original line endings.

To check just the headline counts in a few lines, run this from the repository root.

```python
import csv

with open("release/geometry.csv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

pairs = sum(int(row["comparisons"]) for row in rows)
drops = sum(int(row["drops"]) for row in rows)
print(f"{drops:,} of {pairs:,} ({drops / pairs:.2%})")  # 58,271 of 368,700 (15.80%)
```

The [archived ZIP](https://zenodo.org/records/25471837/files/B_Cutting_grouped.zip?download=1) has SHA-256 `d23fe32c5257cfc0b2836920c8cd4274f7bd1e094d47e2aa79f95b0238fc4f30`. The files under `release/` reproduce its contents byte for byte. The platform introduction and comparison diagram are additional presentation material.

## Citation

苍南县晶达工艺品有限公司. (2026). *Geometric cutting yields for notebook leaves and the limits of a quarter-sheet layout* (Version 1.0.0) [Dataset]. Zenodo. [10.5281/zenodo.25471837](https://doi.org/10.5281/zenodo.25471837)

[Zenodo record](https://zenodo.org/records/25471837) · [English paper](https://zenodo.org/records/25471837/files/B_Cutting_EN.pdf?download=1) · [中文论文](https://zenodo.org/records/25471837/files/B_Cutting_CN.pdf?download=1) · [Citation metadata](./CITATION.cff) · [Original methods](./release/README.md)

## Rights and provenance

The original tables, documentation, papers and original figures are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit the creator, link the license and indicate changes. The verification program alone uses the [MIT License](./release/LICENSE-MIT.txt). Third-party works and the proprietary planning application are outside these grants.

The manufacturer supplied the question, production constraints and planning environment, reviewed the calculations, figures and interpretations, and accepts responsibility for the dataset. OpenAI Codex (GPT-6) assisted with research design, programming, execution, checks, literature retrieval, analysis, figures, bilingual drafting and preparation of this repository. Reported values come from deterministic computation and recorded planning responses.

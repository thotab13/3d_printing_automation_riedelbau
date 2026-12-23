# Floor-Slab Opening Detection (Floor U1)

Automatically detects floor-slab openings (for pipes, cables and technical
installations) in construction plans and produces structured data for
prefabricating the formwork with concrete 3D printing. Prototype.

![Excerpt of a floor plan with slab and wall opening labels](docs/plan_excerpt.png)

## Results on floor U1

| | |
|---|---|
| Plans processed | 6 |
| Label detections | 694 |
| Unique openings after removing duplicates | 591 |
| Slab openings (print target) | 154 (81 round, 73 rectangular) |
| Wall openings | 437 |

These are the pipeline's own counts; they have not been checked against a
manual count.

## How it works

1. **Detect** opening labels in the embedded text of vector PDFs.
   - `DDB` = *Deckendurchbruch* → **slab opening**, the 3D-print target
   - `WDB` = *Wanddurchbruch* → wall opening, listed separately
2. **Interpret** the size: `60/45` is rectangular (L×W in cm), `Ø13` is round
   (diameter in cm). Labels split into two text pieces are rejoined.
3. **Read the slab height** from the nearest `RDOK`/`RDUK` level pair
   (30 cm is assumed when no plausible pair is found).
4. **Remove duplicates**: labels drawn twice on a sheet, and openings that
   appear on several overlapping sheets.
5. **Calculate weight**: concrete volume × 2.4 t/m³.
6. **Export** to Excel and CSV.

## Quick start

```
pip install -r requirements.txt
python run_pipeline.py
```

To process other plans, put PDFs named `SP_<floor>_<number>.pdf` in `data/plans/`.
Output file names and report titles are currently fixed to U1.

## Folder structure

```
├── run_pipeline.py            runs all steps in order
├── requirements.txt
├── src/
│   ├── paths.py               folder and file locations
│   ├── extract_openings.py    1. read labels from the plans
│   ├── dedup_and_export.py    2. match plans, remove duplicates
│   ├── build_excel.py         3. write Excel and CSV
│   └── build_viewer_data.py   4. data for the plan viewer (optional)
├── data/
│   ├── plans/                 input PDFs
│   └── processed/             intermediate JSON
├── outputs/
│   ├── U1_Opening_Report.xlsx slab list, wall list, all detections, summary
│   ├── U1_Slab_Openings.csv   slab openings for the printer pipeline
│   └── previous_version/      earlier opening list
└── docs/
    ├── plan_excerpt.png
    └── debug_images/          alignment and overlay checks
```

## Known limitations

- Only openings with a text label are found. Scanned plans are not supported;
  that would need OCR or a computer-vision step.
- The slab height comes from the nearest level pair, so openings in dense areas
  may need a manual check.
- The `confidence` and `review_needed` columns are placeholders: every row is
  currently marked `high`.
- Positions are label positions in the PDF's unrotated page coordinates,
  at scale 1:50. They are not measured opening centres.
- Plans are only matched when at least 3 labels agree, to avoid false merges.
- The interactive viewer is not in this repository, so step 4 is skipped.

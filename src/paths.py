"""Project folder locations, shared by every pipeline step."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLANS_DIR = ROOT / 'data' / 'plans'
PROCESSED_DIR = ROOT / 'data' / 'processed'
OUTPUT_DIR = ROOT / 'outputs'
VIEWER_DIR = ROOT / 'viewer'

RAW_JSON = PROCESSED_DIR / 'openings_raw.json'
PROCESSED_JSON = PROCESSED_DIR / 'openings_processed.json'
REPORT_XLSX = OUTPUT_DIR / 'U1_Opening_Report.xlsx'
SLAB_CSV = OUTPUT_DIR / 'U1_Slab_Openings.csv'

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

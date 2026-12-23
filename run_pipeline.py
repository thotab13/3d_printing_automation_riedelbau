#!/usr/bin/env python3
"""Run the whole pipeline: extract -> dedup/register -> Excel/CSV -> viewer data.
Usage:  python run_pipeline.py"""
import subprocess, sys
from pathlib import Path

SRC = Path(__file__).resolve().parent / 'src'
STEPS = ['extract_openings.py', 'dedup_and_export.py', 'build_excel.py', 'build_viewer_data.py']

if __name__ == '__main__':
    for step in STEPS:
        print('\n>>', step, flush=True)
        subprocess.check_call([sys.executable, str(SRC / step)])
    print('\nDONE - results are in outputs/')

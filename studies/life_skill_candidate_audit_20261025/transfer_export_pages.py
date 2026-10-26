"""Emit at most two 4-KiB pages for bounded command-tool transport checks.

The orchestration code verifies returned text against expected hashes without
returning transcript text to a model. No model API is called by this helper.
"""
from pathlib import Path
import argparse
import json

parser = argparse.ArgumentParser()
parser.add_argument('directory', type=Path)
parser.add_argument('start', type=int)
parser.add_argument('--count', type=int, default=2)
args = parser.parse_args()
if args.start < 0 or args.count not in (1, 2):
    raise ValueError('Invalid page slice')
manifest = json.loads((args.directory / 'page_manifest.json').read_text())
print(json.dumps([dict(p, text=Path(p['path']).read_text())
                  for p in manifest[args.start:args.start + args.count]],
                 ensure_ascii=False))

import csv
import json
from pathlib import Path
import sys
from collections import defaultdict

root = Path(__file__).resolve().parent
config = json.loads((root / 'config.json').read_text())
assert config['schema_version'] == 1
totals = defaultdict(int)
with (root / 'items.csv').open(newline='') as f:
    for row in csv.DictReader(f):
        totals[row['item']] += int(row['quantity']) * int(row['unit_cents'])
writer = csv.writer(sys.stdout, lineterminator='\n')
writer.writerow(['item', 'revenue_cents'])
for item, total in sorted(totals.items(), key=lambda pair: (-pair[1], pair[0])):
    writer.writerow([item, total])

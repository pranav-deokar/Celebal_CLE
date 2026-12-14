"""Runtime settings; no embedded credentials."""
from pathlib import Path
import os

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'data'
OUT = ROOT / 'outputs'
API = os.getenv('CLE_API_URL', 'https://data.cityofnewyork.us/resource/irx2-vgm4.json')
ZONE_URL = 'https://d37ci6vzurychx.cloudfront.net/misc/taxi_zone_lookup.csv'
LIMIT = int(os.getenv('CLE_SAMPLE_ROWS', '5000'))

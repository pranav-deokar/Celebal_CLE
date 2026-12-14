"""File ingestion, API retrieval and validation."""
import logging
from pathlib import Path
import pandas as pd
import requests

LOG = logging.getLogger(__name__)


def read_file(path: Path) -> pd.DataFrame:
    readers = {'.csv': pd.read_csv, '.json': pd.read_json, '.parquet': pd.read_parquet}
    if path.suffix not in readers:
        raise ValueError(f'Unsupported input: {path.suffix}')
    return readers[path.suffix](path)


def fetch_json(url: str, destination: Path, limit: int) -> pd.DataFrame:
    try:
        response = requests.get(url, params={'$limit': limit}, timeout=60)
        response.raise_for_status()
        rows = response.json()
        if not isinstance(rows, list) or not rows:
            raise ValueError('Expected a nonempty JSON array')
        destination.write_text(response.text, encoding='utf-8')
        LOG.info('Saved %d API records to %s', len(rows), destination)
        return pd.DataFrame(rows)
    except (requests.RequestException, ValueError, OSError):
        LOG.exception('API ingestion failed')
        raise


def normalize(frame: pd.DataFrame) -> pd.DataFrame:
    frame = frame.copy()
    frame.columns = frame.columns.str.lower()
    cols = {'tpep_pickup_datetime': 'pickup_at', 'tpep_dropoff_datetime': 'dropoff_at',
            'pulocationid': 'pickup_zone', 'dolocationid': 'dropoff_zone',
            'vendorid': 'vendor_id', 'payment_type': 'payment_type',
            'passenger_count': 'passenger_count', 'trip_distance': 'trip_distance',
            'fare_amount': 'fare_amount', 'total_amount': 'total_amount'}
    missing = set(cols) - set(frame.columns)
    if missing:
        raise ValueError(f'Missing columns: {sorted(missing)}')
    return frame[list(cols)].rename(columns=cols)


def clean(frame: pd.DataFrame) -> pd.DataFrame:
    frame = frame.copy()
    for c in ['pickup_at', 'dropoff_at']:
        frame[c] = pd.to_datetime(frame[c], errors='coerce')
    for c in ['vendor_id', 'pickup_zone', 'dropoff_zone', 'payment_type',
              'passenger_count', 'trip_distance', 'fare_amount', 'total_amount']:
        frame[c] = pd.to_numeric(frame[c], errors='coerce')
    frame = frame.dropna(subset=['pickup_at', 'dropoff_at', 'vendor_id', 'pickup_zone',
                                'dropoff_zone', 'trip_distance', 'fare_amount', 'total_amount'])
    frame = frame.assign(passenger_count=frame.passenger_count.fillna(0),
                         payment_type=frame.payment_type.fillna(0))
    frame = frame[(frame.dropoff_at >= frame.pickup_at) & (frame.trip_distance >= 0)
                  & (frame.total_amount >= 0) & (frame.fare_amount >= 0)
                  & (frame.passenger_count >= 0)]
    frame = frame.drop_duplicates().reset_index(drop=True)
    LOG.info('Clean rows: %d', len(frame))
    return frame

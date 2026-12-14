"""Week 2: single-file ingestion and cleaning exercise."""
import logging
from pathlib import Path
import pandas as pd
import requests


def ingest(source: Path, output: Path, api: str, limit: int = 100) -> pd.DataFrame:
    logging.basicConfig(level=logging.INFO)
    try:
        readers = {'.csv': pd.read_csv, '.json': pd.read_json, '.parquet': pd.read_parquet}
        raw = readers[source.suffix](source)
        # Round-trip the same source through all three formats.
        raw.to_csv(output / 'raw.csv', index=False)
        raw.to_json(output / 'raw.json', orient='records', date_format='iso')
        raw.to_parquet(output / 'raw.parquet', index=False)
        for suffix, reader in readers.items():
            logging.info('%s rows: %s', suffix, len(reader(output / ('raw' + suffix))))
        response = requests.get(api, params={'$limit': limit}, timeout=60)
        response.raise_for_status()
        if not isinstance(response.json(), list):
            raise ValueError('Unexpected API response')
        (output / 'api_response.json').write_text(response.text, encoding='utf-8')
        raw.columns = raw.columns.str.lower()
        for col in ['tpep_pickup_datetime', 'tpep_dropoff_datetime']:
            raw[col] = pd.to_datetime(raw[col], errors='coerce')
        for col in ['trip_distance', 'fare_amount', 'total_amount', 'pulocationid', 'dolocationid', 'vendorid', 'passenger_count', 'payment_type']:
            raw[col] = pd.to_numeric(raw[col], errors='coerce')
        raw['passenger_count'] = raw.passenger_count.fillna(0)
        raw['payment_type'] = raw.payment_type.fillna(0)
        clean = raw.dropna(subset=['tpep_pickup_datetime','tpep_dropoff_datetime','trip_distance','fare_amount','total_amount','pulocationid','dolocationid','vendorid']).drop_duplicates()
        clean = clean[(clean.tpep_dropoff_datetime >= clean.tpep_pickup_datetime) & (clean.trip_distance >= 0) & (clean.fare_amount >= 0) & (clean.total_amount >= 0) & (clean.passenger_count >= 0)]
        clean.to_parquet(output / 'week02_clean.parquet', index=False)
        logging.info('Cleaned %s rows', len(clean))
        return clean
    except (OSError, KeyError, ValueError, requests.RequestException):
        logging.exception('Ingestion failed')
        raise

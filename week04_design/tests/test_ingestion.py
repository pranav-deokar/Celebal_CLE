import pandas as pd
import pytest
from taxi.ingestion import clean, normalize, read_file


def sample() -> pd.DataFrame:
    # Synthetic rows are unit test fixtures only, never submitted as real trips.
    return pd.DataFrame({'tpep_pickup_datetime':['2025-01-01 10:00:00'],
                         'tpep_dropoff_datetime':['2025-01-01 10:10:00'],
                         'pulocationid':[1], 'dolocationid':[2], 'vendorid':[1],
                         'payment_type':[1], 'passenger_count':[None],
                         'trip_distance':[2.5], 'fare_amount':[10], 'total_amount':[12]})


def test_clean_duplicates_and_nulls():
    frame = pd.concat([sample(), sample()], ignore_index=True)
    result = clean(normalize(frame))
    assert len(result) == 1
    assert result.iloc[0].passenger_count == 0


def test_invalid_date():
    frame = sample()
    frame.loc[0, 'tpep_pickup_datetime'] = 'invalid'
    assert clean(normalize(frame)).empty


def test_read_and_reject_extension(tmp_path):
    path = tmp_path / 'trip.csv'
    sample().to_csv(path, index=False)
    assert len(read_file(path)) == 1
    with pytest.raises(ValueError):
        read_file(tmp_path / 'trip.xml')

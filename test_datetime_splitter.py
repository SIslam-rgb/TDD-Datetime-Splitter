import pytest
import pandas as pd
from datetime_splitter import datetime_splitter

# helper function to build a test dataframe cleanly
def make_df(starts, ends):
    return pd.DataFrame({
        'id_driver_public': ['ABC123'],
        'driver_first_name': ['John'],
        'driver_last_name': ['Doe'],
        'available_start_datetime': starts,
        'available_end_datetime': ends
    })

# 1. same day — no split needed, row count stays the same
def test_same_day():
    df = make_df(['2020-07-08 10:00:00'], ['2020-07-08 14:00:00'])
    result = datetime_splitter(df)
    assert len(result) == 1
    print(f"\ntest_same_day output:\n{result}")

# 2. one midnight overlap — one row becomes two
def test_midnight_overlap():
    df = make_df(['2020-07-08 22:30:00'], ['2020-07-09 02:30:00'])
    result = datetime_splitter(df)
    assert len(result) == 2
    print(f"\ntest_midnight_overlap output:\n{result}")

# 3. spans multiple days — one row becomes three
def test_multi_day():
    df = make_df(['2020-07-08 08:00:00'], ['2020-07-10 16:00:00'])
    result = datetime_splitter(df)
    assert len(result) == 3
    print(f"\ntest_multi_day output:\n{result}")
    
# 4. end before start — should raise ValueError
def test_end_before_start():
    df = make_df(['2020-07-08 10:00:00'], ['2020-07-07 10:00:00'])
    with pytest.raises(ValueError):
        datetime_splitter(df)

# 5. invalid datetime string — should raise ValueError
def test_invalid_input():
    df = make_df(['not a date'], ['also not a date'])
    with pytest.raises(ValueError):
        datetime_splitter(df)
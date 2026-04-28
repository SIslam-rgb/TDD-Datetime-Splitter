import pytest
from datetime_splitter import datetime_splitter

#1. start date and end date are the same day, row = 1
#2. start date and end date have a midnight overlap, then row = 2
#3. start date and end date differ by multiple days, row > 2
#4. end date is before start, show an error
#5. show error if input is not datetime

def test_same_day():
    assert datetime_splitter("2026-04-28 08:30:00","2026-04-28 16:30:00") == 1

def test_midnight_overlap():
    assert datetime_splitter("2026-04-28 22:30:00","2026-04-29 02:30:00") == 2

def test_multi_day():
    assert datetime_splitter("2026-04-28 08:30:00","2026-04-30 16:30:00") == 3

def test_end_before_start():
    with pytest.raises(ValueError):
        datetime_splitter("2026-04-28 08:30:00","2026-04-20 16:30:00")

def test_invalid_input():
    with pytest.raises(ValueError):
        datetime_splitter("start","end")

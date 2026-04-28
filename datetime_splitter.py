import pandas as pd

def datetime_splitter(start,end):

    try:
        start = pd.to_datetime(start)
        end = pd.to_datetime(end)
    except ValueError:
        raise ValueError(f"{start} and {end} are not valid dateitems")
    
    if end < start:
        raise ValueError(f"{end} cannot be before {start}")
    
    difference_days = (end.date() - start.date()).days

    rows_needed = difference_days + 1

    return rows_needed

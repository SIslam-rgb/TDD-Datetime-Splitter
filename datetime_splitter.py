import pandas as pd

def datetime_splitter(df):
    new_rows = []
    rows_to_drop = []

    for index, row in df.iterrows():
        start = pd.to_datetime(row['available_start_datetime'])
        end = pd.to_datetime(row['available_end_datetime'])

        if end < start:
            raise ValueError(f"Row {index}: end {end} is before start {start}")

        difference_days = (end.date() - start.date()).days

        # same day — nothing to do
        if difference_days == 0:
            continue

        rows_needed = difference_days + 1  # minimum 2 rows

        # loop through each day in the range
        for day in range(rows_needed):

            if day == 0:
                # first row — original start to end of that day (23:59:59)
                split_start = start
                split_end = start.normalize() + pd.Timedelta(days=1) - pd.Timedelta(seconds=1)

            elif day == rows_needed - 1:
                # last row — start of final day (00:00:00) to original end
                split_start = end.normalize()
                split_end = end

            else:
                # middle rows — full day 00:00:00 to 23:59:59
                split_start = start.normalize() + pd.Timedelta(days=day)
                split_end = start.normalize() + pd.Timedelta(days=day+1) - pd.Timedelta(seconds=1)

            # build new row preserving all original fields
            new_row = row.to_dict()
            new_row['available_start_datetime'] = split_start
            new_row['available_end_datetime'] = split_end
            new_rows.append(new_row)

        # mark original row for removal after loop
        rows_to_drop.append(index)

    # drop original rows that were split
    df = df.drop(rows_to_drop)

    # add all new split rows
    if new_rows:
        df = pd.concat([df, pd.DataFrame(new_rows)], ignore_index=True)

    # sort by driver and start time
    df = df.sort_values(['id_driver_public', 'available_start_datetime']).reset_index(drop=True)

    return df
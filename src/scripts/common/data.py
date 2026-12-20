import argparse

import pandas as pd


def parse_version_string():
    parser = argparse.ArgumentParser()
    parser.add_argument('version_string')
    return parser.parse_args().version_string


def read_dataset(dataset, index_column=None):
    """Read a dataset's CSV, treating only empty cells as missing (NaN)."""
    return pd.read_csv(dataset.source_path, index_col=index_column, keep_default_na=False, na_values=[''])


def read_dataset_with_nulls(dataset, index_column=None):
    """Read a dataset's CSV with missing cells as None, so each format can write its own null."""
    data_frame = read_dataset(dataset, index_column)
    # pandas 3 text columns can't hold None, so convert to object dtype first
    return data_frame.astype(object).where(data_frame.notna(), None)


def read_records_by_key(dataset):
    """Return {key value: row as dict} for every row, keyed by the dataset's key column."""
    data_frame = read_dataset_with_nulls(dataset)
    return {row[dataset.key_column]: row.to_dict() for _, row in data_frame.iterrows()}

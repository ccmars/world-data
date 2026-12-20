import json

from common.config import DATASETS
from common.data import read_records_by_key

JSON_INDENT = 2


def main():
    for dataset in DATASETS:
        with open(dataset.output_path('json', 'json'), 'w', encoding='utf-8') as file:
            json.dump(read_records_by_key(dataset), file, indent=JSON_INDENT)


if __name__ == '__main__':
    main()

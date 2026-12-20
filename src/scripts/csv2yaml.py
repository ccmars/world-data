import yaml

from common.config import DATASETS, REPOSITORY_URL
from common.data import parse_version_string, read_records_by_key


def main():
    version_string = parse_version_string()
    for dataset in DATASETS:
        with open(dataset.output_path('yml', 'yml'), 'w', encoding='utf-8') as file:
            file.write(f'# {dataset.title}\n# YAML | {version_string}\n# {REPOSITORY_URL}\n')
            yaml.dump(read_records_by_key(dataset), file)


if __name__ == '__main__':
    main()

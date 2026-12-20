from common.config import COUNTRIES, DATASETS, REPOSITORY_URL
from common.data import parse_version_string, read_dataset_with_nulls

# Countries lead with their numeric code; the other tables lead with their key column
INDEX_COLUMN_OVERRIDES = {COUNTRIES.name: 'number'}


def build_markdown(dataset, version_string):
    index_column = INDEX_COLUMN_OVERRIDES.get(dataset.name, dataset.key_column)
    table = read_dataset_with_nulls(dataset, index_column).to_markdown()
    return f'# {dataset.title}\n## Markdown | {version_string} | {REPOSITORY_URL}\n{table}'


def main():
    version_string = parse_version_string()
    for dataset in DATASETS:
        with open(dataset.output_path('md', 'md'), 'w', encoding='utf-8') as file:
            file.write(build_markdown(dataset, version_string))


if __name__ == '__main__':
    main()

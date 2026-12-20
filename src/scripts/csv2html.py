from html import escape

from common.config import DATASETS, REPOSITORY_URL
from common.data import parse_version_string, read_dataset_with_nulls

LANGUAGE_COLUMN_PREFIX = 'lang'


def build_select(data_frame, key_column, language_column):
    """Build a <select> of every row, sorted and labeled by one language column."""
    lines = [f'        <select name="{language_column}">\n']
    for _, row in data_frame.sort_values(by=language_column).iterrows():
        lines.append(f'            <option value="{escape(row[key_column])}">{escape(row[language_column])}</option>\n')
    lines.append('        </select>\n\n')
    return ''.join(lines)


def build_page(dataset, version_string):
    data_frame = read_dataset_with_nulls(dataset)
    language_columns = [column for column in data_frame.columns if column.startswith(LANGUAGE_COLUMN_PREFIX)]
    selects = ''.join(build_select(data_frame, dataset.key_column, column) for column in language_columns)
    return (
        '<!DOCTYPE html>\n'
        '<html>\n'
        '    <head>\n'
        f'        <title>{escape(dataset.title)}</title>\n'
        '    </head>\n'
        '    <body>\n'
        f'        <h1>{escape(dataset.title)}</h1>\n'
        f'        <h2>HTML | {version_string}</h2>\n'
        f'        <h2><a href="{REPOSITORY_URL}" target="_blank">{REPOSITORY_URL}</a></h2>\n\n'
        f'{selects}'
        '    </body>\n'
        '</html>\n'
    )


def main():
    version_string = parse_version_string()
    for dataset in DATASETS:
        with open(dataset.output_path('html', 'html'), 'w', encoding='utf-8') as file:
            file.write(build_page(dataset, version_string))


if __name__ == '__main__':
    main()

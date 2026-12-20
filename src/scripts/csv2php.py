from common.config import DATASETS, REPOSITORY_URL
from common.data import parse_version_string, read_records_by_key

INDENT = '    '

# Characters with special meaning inside a double-quoted PHP string
PHP_STRING_ESCAPES = str.maketrans({'\\': '\\\\', '"': '\\"', '$': '\\$'})


def to_php_string(value):
    return '"' + str(value).translate(PHP_STRING_ESCAPES) + '"'


def to_php_array(data, indent=''):
    """Format a dict, list, or scalar as a PHP literal, nesting arrays one indent deeper."""
    if data is None:
        return 'null'
    if isinstance(data, dict):
        items = [f'{to_php_string(key)} => {to_php_array(value, indent + INDENT)}' for key, value in data.items()]
    elif isinstance(data, list):
        items = [to_php_array(value, indent + INDENT) for value in data]
    else:
        return to_php_string(data)
    return '[\n' + ',\n'.join(indent + INDENT + item for item in items) + '\n' + indent + ']'


def build_php(dataset, version_string):
    return (
        '<?php\n'
        f'// {dataset.title}\n'
        f'// PHP | {version_string}\n'
        f'// {REPOSITORY_URL}\n'
        f'${dataset.table_name} = {to_php_array(read_records_by_key(dataset))};\n'
    )


def main():
    version_string = parse_version_string()
    for dataset in DATASETS:
        with open(dataset.output_path('php', 'php'), 'w', encoding='utf-8') as file:
            file.write(build_php(dataset, version_string))


if __name__ == '__main__':
    main()

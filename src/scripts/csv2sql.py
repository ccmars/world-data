from common.config import COUNTRIES, CURRENCIES, DATASETS, LANGUAGES, REPOSITORY_URL
from common.data import parse_version_string, read_dataset_with_nulls

PRIMARY_KEY_COLUMNS = {
    COUNTRIES.name: 'number',
    CURRENCIES.name: 'number',
    LANGUAGES.name: 'alpha2',
}
UNIQUE_COLUMN_PREFIX = 'alpha'


def format_sql_value(value):
    if value is None:
        return 'NULL'
    if isinstance(value, str):
        return "'" + value.replace("'", "''") + "'"
    return str(value)


def sql_type_for(column):
    if column == 'number':
        return 'smallint NOT NULL'
    if column.startswith('alpha'):
        code_length = column[len('alpha'):]
        return f'varchar({code_length}) NOT NULL'
    if column == 'decimals':
        return "tinyint NOT NULL DEFAULT '2'"
    if column.startswith('lang'):
        return 'varchar(48) NOT NULL'
    if column == 'tld':
        return 'varchar(4) NOT NULL'
    if column.startswith('symbol'):
        return 'varchar(24) DEFAULT NULL'
    return 'varchar(64) NOT NULL'


def is_unique_column(column):
    return column == 'number' or column.startswith(UNIQUE_COLUMN_PREFIX)


def build_create_table(dataset, columns):
    column_definitions = ',\n'.join(f'  `{column}` {sql_type_for(column)}' for column in columns)
    return (
        f'DROP TABLE IF EXISTS `{dataset.table_name}`;\n'
        f'CREATE TABLE `{dataset.table_name}` (\n'
        f'{column_definitions}\n'
        f") ENGINE=MyISAM DEFAULT CHARSET=UTF8MB4 COMMENT='{dataset.title}';\n\n"
    )


def build_insert(dataset, data_frame):
    column_list = ', '.join(f'`{column}`' for column in data_frame.columns)
    formatted = data_frame.map(format_sql_value)
    rows = ',\n'.join('(' + ', '.join(row) + ')' for row in formatted.itertuples(index=False))
    return f'INSERT INTO `{dataset.table_name}` ({column_list}) VALUES\n{rows};\n'


def build_alter_table(dataset, columns):
    clauses = [f'  ADD PRIMARY KEY (`{PRIMARY_KEY_COLUMNS[dataset.name]}`)']
    clauses += [f'  ADD UNIQUE (`{column}`)' for column in columns if is_unique_column(column)]
    return f'\nALTER TABLE `{dataset.table_name}`\n' + ',\n'.join(clauses) + ';\n'


def build_sql(dataset, version_string):
    data_frame = read_dataset_with_nulls(dataset)
    return (
        f'-- {dataset.title}\n'
        f'-- SQL Table | {version_string}\n'
        f'-- {REPOSITORY_URL}\n\n'
        + build_create_table(dataset, data_frame.columns)
        + build_insert(dataset, data_frame)
        + build_alter_table(dataset, data_frame.columns)
    )


def main():
    version_string = parse_version_string()
    for dataset in DATASETS:
        with open(dataset.output_path('sql', 'sql'), 'w', encoding='utf-8') as file:
            file.write(build_sql(dataset, version_string))


if __name__ == '__main__':
    main()

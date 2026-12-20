from dataclasses import dataclass

# Paths are relative to the repository root, which is where main.py runs the scripts from
SOURCE_DIRECTORY = 'src/data'
OUTPUT_DIRECTORY = 'dist'
REPOSITORY_URL = 'https://github.com/ccmars/world-data'


@dataclass(frozen=True)
class Dataset:
    name: str
    title: str
    key_column: str

    @property
    def table_name(self):
        return f'world_{self.name}'

    @property
    def source_path(self):
        return f'{SOURCE_DIRECTORY}/{self.table_name}.csv'

    def output_path(self, format_directory, extension):
        return f'{OUTPUT_DIRECTORY}/{format_directory}/{self.table_name}.{extension}'


COUNTRIES = Dataset('countries', 'World Countries (ISO 3166)', 'alpha2')
CURRENCIES = Dataset('currencies', 'World Currencies (ISO 4217)', 'alpha3')
LANGUAGES = Dataset('languages', 'World Languages (ISO 639)', 'alpha2')

DATASETS = (COUNTRIES, CURRENCIES, LANGUAGES)

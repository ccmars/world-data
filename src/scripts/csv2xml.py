import xml.dom.minidom
import xml.etree.ElementTree as ET

from common.config import DATASETS, REPOSITORY_URL
from common.data import parse_version_string, read_records_by_key

XML_INDENT = '  '


def prettify_xml(element):
    rough_string = ET.tostring(element, 'utf-8')
    return xml.dom.minidom.parseString(rough_string).toprettyxml(indent=XML_INDENT)


def build_tree(dataset, version_string):
    """Build <name> with header comments, then one child per row named by its key value."""
    root = ET.Element(dataset.name)
    for comment in (dataset.title, f'XML | {version_string}', REPOSITORY_URL):
        root.append(ET.Comment(comment))

    for key, record in read_records_by_key(dataset).items():
        item = ET.SubElement(root, str(key))
        for field, value in record.items():
            element = ET.SubElement(item, field)
            if value is not None: # Leave missing values as empty elements
                element.text = str(value)
    return root


def main():
    version_string = parse_version_string()
    for dataset in DATASETS:
        with open(dataset.output_path('xml', 'xml'), 'w', encoding='utf-8') as file:
            file.write(prettify_xml(build_tree(dataset, version_string)))


if __name__ == '__main__':
    main()

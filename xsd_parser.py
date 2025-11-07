# xsd_parser.py - extracts element names from XSDs
from lxml import etree
import glob, os

def extract_elements(xsd_path):
    ns={'xs':'http://www.w3.org/2001/XMLSchema'}
    tree = etree.parse(xsd_path)
    names = set()
    for el in tree.findall('.//xs:element', namespaces=ns):
        n = el.get('name')
        if n:
            names.add(n)
    return sorted(list(names))

if __name__=='__main__':
    for f in glob.glob(os.path.join(os.path.dirname(__file__), 'etax_xsd', '*.xsd')):
        print(f, extract_elements(f))

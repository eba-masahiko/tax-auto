# mapper.py - year-based JSON mapping loader and simple map function
import json, os, glob
from typing import Dict
from lxml import etree

MAPPINGS_DIR = os.path.join(os.path.dirname(__file__), 'mappings')
XSD_DIR = os.path.join(os.path.dirname(__file__), 'etax_xsd')

def load_mapping(year: int = None) -> Dict[str, str]:
    files = sorted(glob.glob(os.path.join(MAPPINGS_DIR, '*.json')))
    if not files:
        raise FileNotFoundError('No mapping files found in backend/mappings. Please add year JSON mapping.')
    if year:
        candidate = os.path.join(MAPPINGS_DIR, f'{year}.json')
        if os.path.exists(candidate):
            files = [candidate]
        else:
            print(f'Warning: mapping for {year} not found; falling back to latest.')
    with open(files[-1], 'r', encoding='utf-8') as f:
        return json.load(f)

def map_fields_to_etax(ocr_results, year: int = None):
    mapping = load_mapping(year)
    joined = '\n'.join([r.get('text','') for r in ocr_results])
    mapped = {}
    import re
    for label, tag in mapping.items():
        pattern = fr'{label}[:：\s]*([\d,\-\w一-龥\s]+)'
        m = re.search(pattern, joined)
        if m:
            mapped[tag] = m.group(1).strip()
    mapped['RawOCR'] = joined[:2000]
    return mapped

def generate_mapping_skeleton():
    # Parse XSDs and create a skeleton mapping JSON (element name -> empty string)
    xsds = glob.glob(os.path.join(XSD_DIR, '*.xsd'))
    skeleton = {}
    for x in xsds:
        try:
            tree = etree.parse(x)
            ns = {'xs':'http://www.w3.org/2001/XMLSchema'}
            for elem in tree.findall('.//xs:element', namespaces=ns):
                name = elem.get('name')
                if name and len(name)<100:
                    skeleton[name]=""
        except Exception as e:
            skeleton['parse_error']=str(e)
    return skeleton

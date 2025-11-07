# signing_test.py - creates sample XML and demonstrates where to embed a KMS signature
from lxml import etree as LET
from signxml import XMLSigner, methods
import os
from kms_interface import KMSInterface

OUTPUT='output'
os.makedirs(OUTPUT, exist_ok=True)

def make_sample_xml(path=os.path.join(OUTPUT,'sample.xml')):
    root = LET.Element('IncomeTaxReturn')
    meta = LET.SubElement(root,'Meta')
    LET.SubElement(meta,'GeneratedAt').text='2025-01-01T00:00:00'
    data = LET.SubElement(root,'Data')
    LET.SubElement(data,'TaxPayer_Name').text='山田花子'
    tree = LET.ElementTree(root)
    tree.write(path, encoding='utf-8', xml_declaration=True)
    return path

if __name__=='__main__':
    xml = make_sample_xml()
    kms = KMSInterface()
    # read bytes to sign (production: canonicalize XML, compute digest, ask KMS to sign digest)
    data = open(xml,'rb').read()
    try:
        sig = kms.sign(data)
        out = os.path.join(OUTPUT,'sample_signature.bin')
        with open(out,'wb') as f:
            f.write(sig)
        print('Signature bytes written to',out)
        # Note: To create XMLDSig, use signxml with private key or use KMS-provided signature to build <Signature> element.
    except Exception as e:
        print('Signing failed:', e)

from flask import Flask, request, jsonify, send_file
import os
from werkzeug.utils import secure_filename
from mapper import load_mapping, map_fields_to_etax, generate_mapping_skeleton
from ocr_compare import tesseract_ocr, vision_ocr
from signing_test import make_sample_xml
from kms_interface import KMSInterface

app = Flask(__name__)
UPLOAD='uploads'
OUTPUT='output'
os.makedirs(UPLOAD, exist_ok=True)
os.makedirs(OUTPUT, exist_ok=True)

@app.route('/api/compare', methods=['POST'])
def compare():
    f = request.files.get('file')
    if not f:
        return jsonify({'error':'no file'}),400
    filename = secure_filename(f.filename)
    path = os.path.join(UPLOAD, filename)
    f.save(path)
    t = tesseract_ocr(path)
    v = vision_ocr(path)
    from difflib import SequenceMatcher
    sim = None
    if not str(v).startswith('Vision'):
        sim = SequenceMatcher(a=v,b=t).ratio()
    return jsonify({'tesseract': t, 'vision': v, 'similarity': sim})

@app.route('/api/map/generate', methods=['POST'])
def gen_map():
    out = generate_mapping_skeleton()
    return jsonify({'mapping_skeleton': out})

@app.route('/api/map/apply', methods=['POST'])
def apply_map():
    # expects files[] upload, optional year param
    files = request.files.getlist('files')
    year = request.form.get('year')
    saved = []
    for f in files:
        filename = secure_filename(f.filename)
        path = os.path.join(UPLOAD, filename)
        f.save(path)
        saved.append(path)
    # run OCR and map
    ocrs = []
    for s in saved:
        ocrs.append({'filename': os.path.basename(s), 'text': tesseract_ocr(s)})
    mapped = map_fields_to_etax(ocrs, int(year) if year else None)
    return jsonify({'mapped': mapped})

@app.route('/api/sign', methods=['POST'])
def sign():
    xml = make_sample_xml()
    kms = KMSInterface()
    data = open(xml,'rb').read()
    sig = kms.sign(data)
    outpath = os.path.join(OUTPUT, 'sample_kms_signature.bin')
    with open(outpath,'wb') as f:
        f.write(sig)
    return send_file(outpath, as_attachment=True)

if __name__=='__main__':
    app.run(host='0.0.0.0',port=5000,debug=True)

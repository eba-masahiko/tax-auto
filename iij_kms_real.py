# iij_kms_real.py - DETAILED TEMPLATE (SAFE)
# This file is a template showing how to call IIJ GIO KMS signing API.
# It does NOT contain credentials. Replace placeholders and adapt to IIJ's current API.

import os, requests, hashlib, base64

API_BASE = os.getenv('IIJ_API_BASE')
API_KEY = os.getenv('IIJ_API_KEY')
KEY_ID = os.getenv('IIJ_KEY_ID')

# Example: compute SHA-256 digest and send to KMS for detached signing
# Some KMS services prefer signing the digest rather than entire XML bytes.

def sign_with_iij_digest(data: bytes) -> bytes:
    if not API_BASE or not API_KEY or not KEY_ID:
        raise EnvironmentError('IIJ config missing; set IIJ_API_BASE, IIJ_API_KEY, IIJ_KEY_ID')
    # Compute digest
    digest = hashlib.sha256(data).digest()
    digest_b64 = base64.b64encode(digest).decode('ascii')
    # Construct request (placeholder path and body)
    url = f"{API_BASE}/kms/v1/keys/{KEY_ID}/sign"
    headers = {
        'Authorization': f'Bearer {API_KEY}',
        'Content-Type': 'application/json'
    }
    body = {
        'algorithm': 'RSASSA-PKCS1-v1_5-SHA256',
        'digest': digest_b64,
        'digestEncoding': 'base64'
    }
    resp = requests.post(url, headers=headers, json=body, timeout=30)
    if resp.status_code != 200:
        raise RuntimeError(f'IIJ sign API failed: {resp.status_code} {resp.text}')
    # Expecting base64 signature in JSON response -> decode
    j = resp.json()
    sig_b64 = j.get('signature') or j.get('signed') or None
    if not sig_b64:
        raise RuntimeError('No signature field in IIJ response; adapt template to actual field')
    return base64.b64decode(sig_b64)

# Guidance:
# - Confirm endpoint path and request format with IIJ support docs.
# - Use HTTPS and OAuth/Token-based auth as IIJ requires.
# - Prefer performing signing in a network segment with restricted egress.
# - Validate signature value and embed into XMLDSig structure on the client side.

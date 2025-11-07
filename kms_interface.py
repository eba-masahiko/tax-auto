# kms_interface.py - selects real IIJ implementation if enabled, otherwise mock
import os
USE_REAL = os.getenv('USE_IIJ_REAL','0')=='1'
if USE_REAL:
    try:
        from kms.iij_kms_real import sign_with_iij_digest as real_sign
        class KMSInterface:
            def sign(self, data: bytes) -> bytes:
                return real_sign(data)
            def get_key_id(self):
                return os.getenv('IIJ_KEY_ID')
    except Exception as e:
        print('Failed to import IIJ real module:', e)
        USE_REAL=False

if not USE_REAL:
    from kms.iij_kms import get_kms
    class KMSInterface:
        def __init__(self):
            self._p = get_kms()
        def sign(self, data: bytes) -> bytes:
            return self._p.sign(data)
        def get_key_id(self):
            return self._p.get_key_id()

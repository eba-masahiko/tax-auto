# iij_kms.py - mock IIJ KMS implementation for dev
import hashlib
class IIJKMS:
    def __init__(self,key_id='mock-key'):
        self.key_id=key_id
    def sign(self,data:bytes)->bytes:
        h=hashlib.sha256()
        h.update(data)
        return h.digest()
    def get_key_id(self):
        return self.key_id

def get_kms():
    return IIJKMS()

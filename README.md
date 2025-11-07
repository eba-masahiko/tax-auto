tax-auto-v6 (near-production template)

This package contains:
- Frontend skeleton with OCR dashboard and accessible UI
- Backend Flask APIs: /api/compare, /api/map/generate, /api/map/apply, /api/sign
- Mapper with XSD->JSON skeleton generator to help create year-based mapping files
- IIJ KMS real-call template (backend/kms/iij_kms_real.py) and a mock for dev

SECURITY: No secrets or private keys are included. Configure environment variables per .env.example.

To proceed to production:
1) Obtain official e-Tax XSDs and place them in backend/etax_xsd/
2) Implement IIJ API details in backend/kms/iij_kms_real.py with IIJ's spec and set USE_IIJ_REAL=1
3) Ensure KMS usage and keys are managed by IIJ or HSM; do not store keys in repo.

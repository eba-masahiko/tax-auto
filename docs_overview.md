tax-auto-v6 docs overview

This package is intended as a near-production template. Steps to enable:

1. XSD mapping
 - Download official e-Tax XSDs from the National Tax Agency and place them under backend/etax_xsd/
 - Call POST /api/map/generate to get a mapping skeleton you can fill per fiscal year

2. OCR benchmarking
 - Use backend/api/compare endpoint or backend/ocr_compare.py to compare Tesseract and Google Vision
 - Populate frontend dashboard with per-document-type accuracy

3. IIJ KMS integration
 - Replace placeholders in backend/kms/iij_kms_real.py with actual IIJ endpoints and authentication
 - Use environment variables to supply API keys (do NOT place keys in code)
 - Set USE_IIJ_REAL=1 to switch runtime to real KMS

Security reminders:
 - Keys must be stored in an HSM/KMS and not in the code repository
 - Use restricted network zones for signing operations

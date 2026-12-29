# Contributing to AegisSeal

Thank you for helping make AegisSeal stronger! Please never commit real private keys, personal paths, or live system dumps.

## Priority Areas ("Help Wanted")
1. **RFC 3161 Timestamping:** Attach external TSA tokens to `GOV_V9_READY` bundles.
2. **Hardware Key Support (TPM 2.0 / PKCS#11):** Sign manifests without exposing `.pem`/`.hex` keys on disk.
3. **Real Windows Testing:** Validate collector parity and permissions across Windows environments.

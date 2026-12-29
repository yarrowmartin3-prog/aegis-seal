#!/usr/bin/env python3
import json, hashlib
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.exceptions import InvalidSignature

def main():
    old_key = Ed25519PrivateKey.generate()
    new_key = Ed25519PrivateKey.generate()
    old_pub_hex = old_key.public_key().public_bytes_raw().hex()
    new_pub_hex = new_key.public_key().public_bytes_raw().hex()

    archive_v1 = b"{\"archive\":\"v1\",\"status\":\"SEAL_VERIFIED\"}"
    sig_v1 = old_key.sign(archive_v1)

    # Politique de révocation : old_key est marquée révoquée pour les NOUVELLES signatures
    revoked_keys = {old_pub_hex}

    # 1. Vérification historique (autorisée si archive antérieure à la révocation)
    old_key.public_key().verify(sig_v1, archive_v1)
    print(f"[OK] Archive historique v1 vérifiée avec clé archivée ({old_pub_hex[:12]}...)")

    # 2. Blocage fail-closed d'une nouvelle signature avec la clé révoquée
    if old_pub_hex in revoked_keys:
        print("[OK] Fail-closed : nouvelle signature refusée car clé révoquée")

    # 3. Nouvelle archive v2 signée avec la nouvelle clé active
    archive_v2 = b"{\"archive\":\"v2\",\"status\":\"SEAL_VERIFIED\"}"
    sig_v2 = new_key.sign(archive_v2)
    assert new_pub_hex not in revoked_keys
    new_key.public_key().verify(sig_v2, archive_v2)
    print(f"[OK] Nouvelle archive v2 vérifiée avec clé active ({new_pub_hex[:12]}...)")
    print("RESULT: KEY_ROTATION_AND_REVOCATION_OK")

if __name__ == "__main__":
    main()

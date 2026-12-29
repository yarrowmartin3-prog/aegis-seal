#!/usr/bin/env python3
import hashlib, json, sys, tempfile, pathlib
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

def main():
    manifest = {"project": "AegisSeal", "version": "9.1-quorum-demo", "keys": "EXAMPLE_ONLY_DO_NOT_USE"}
    payload = json.dumps(manifest, sort_keys=True).encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()

    # Deux identités distinctes (opérateur + superviseur)
    op_key = Ed25519PrivateKey.generate()
    sup_key = Ed25519PrivateKey.generate()

    sig_op = op_key.sign(payload)
    sig_sup = sup_key.sign(payload)

    # Vérification 4-eyes (--quorum 2)
    verified = 0
    for label, pub, sig in [("operator", op_key.public_key(), sig_op), ("supervisor", sup_key.public_key(), sig_sup)]:
        pub.verify(sig, payload)
        verified += 1
        print(f"[OK] signature verified: {label}")

    assert verified >= 2, "QUORUM_FAILED"
    print(f"RESULT: quorum_satisfied=true (2/2) sha256={digest[:16]}...")

if __name__ == "__main__":
    main()

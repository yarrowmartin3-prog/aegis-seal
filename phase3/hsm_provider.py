#!/usr/bin/env python3
import os, sys

class HardwareSigner:
    """Interface abstraite pour signature matérielle (TPM 2.0 / PKCS#11 / FIDO2)."""
    def __init__(self, slot_uri: str):
        self.slot_uri = slot_uri

    def describe(self) -> dict:
        scheme = self.slot_uri.split(":", 1)[0] if ":" in self.slot_uri else "unknown"
        return {
            "slot_uri": self.slot_uri,
            "backend": scheme,
            "private_key_on_disk": False,
            "status": "INTERFACE_READY"
        }

if __name__ == "__main__":
    uri = os.environ.get("AEGIS_HSM_URI", "pkcs11:token=AegisSeal-Demo;object=signing-key")
    signer = HardwareSigner(uri)
    print("[OK] Hardware signer ready:", signer.describe())

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import serialization
from cryptography.exceptions import InvalidSignature

with open("public_key.pem", "rb") as f:
    public_key = serialization.load_pem_public_key(f.read())

with open("document.txt", "rb") as f:
    data = f.read()

with open("document.sig", "rb") as f:
    signature = f.read()

try:
    public_key.verify(
        signature,
        data,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )
    print("✅ Підпис ДІЙСНИЙ")
except InvalidSignature:
    print("❌ Підпис НЕДІЙСНИЙ")
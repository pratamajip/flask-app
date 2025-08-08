import hashlib
import base64

def calculate_pdf_digest(pdf_path):
    with open(pdf_path, "rb") as f:
        pdf_data = f.read()
    # digest = hashlib.sha256(pdf_data).digest()
    digest_base64 = base64.b64encode(hashlib.sha256(pdf_data).digest()).decode('utf-8')
    return digest_base64  # Kembalikan dalam format base64

pdf_path = "document.pdf"
pdf_digest = calculate_pdf_digest(pdf_path)
print("PDF Digest (SHA-256):", pdf_digest)

# jRX8JxysmS6maYkYrz0Pydb4hza2LRUQm6z8XVgju5w=
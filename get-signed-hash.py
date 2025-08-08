import hashlib
import requests
import base64
import requests

# Konfigurasi external signing service
SIGNING_API_URL = "https://api-bsre.bssn.go.id/esign/v2/api/entity/sign/hash-v2"
API_KEY = "eyJ4NXQiOiJOVGRtWmpNNFpEazNOalkwWXpjNU1tWm1PRGd3TVRFM01XWXdOREU1TVdSbFpEZzROemM0WkEiLCJraWQiOiJNell4TW1Ga09HWXdNV0kwWldObU5EY3hOR1l3WW1NNFpUQTNNV0kyTkRBelpHUXpOR00wWkdSbE5qSmtPREZrWkRSaU9URmtNV0ZoTXpVMlpHVmxOZ19SUzI1NiIsImFsZyI6IlJTMjU2In0.eyJzdWIiOiJic3JlIiwiYXV0IjoiQVBQTElDQVRJT04iLCJhdWQiOiI1X2FKNmpvRTZlTGJITFRHUElNMG5HOENIQ1FhIiwiYmluZGluZ190eXBlIjoicmVxdWVzdCIsIm5iZiI6MTc0MTY3NzM4MSwiYXpwIjoiNV9hSjZqb0U2ZUxiSExUR1BJTTBuRzhDSENRYSIsInNjb3BlIjoiZGVmYXVsdCIsImlzcyI6Imh0dHBzOlwvXC8xMC4yMDEuMjMuODE6OTQ0M1wvb2F1dGgyXC90b2tlbiIsImV4cCI6MTc0MTY4MDk4MSwiaWF0IjoxNzQxNjc3MzgxLCJiaW5kaW5nX3JlZiI6ImU0NzQ4MjVjZDNmZjI0OTlmNmVjNzI5YzYyYjBkNmQ5IiwianRpIjoiZDI3Yjk5NzctNzYzZi00NTBhLTliNTMtZTZlODRlYmJhOWQ1In0.QttMp1HAuaDMvzXtTkhgkLQ3iwIKq42xPrzlw57Ti2i_li4MhwQauORwxfAqgVmH_7QcG2fnexXP_8HJdZ6e1RGXKqGR1Gkg4qQgpLmRSHlRgLfuP7bxEHFppkk80dWmnSbBE99qVME_2CF9DuGyyyLfSXMg6s68NMAqlJ43Fu3Wq9iEzjQmvS88P6Pbt32lkq0YUNI6dxXBMHlNAH-h3Y_nXCXb9BrSaKw50B7baOUksVt5FSSfDj3IqkGAnaIycd4oYgnQIUTRk6Z6LpTlvnVl200VAHTv13uhYx2oeRMD8JngA-fFsPUVjcKCOdVUfejYugn-bCumscnYw87lNw"

def calculate_pdf_digest(pdf_path):
    """ Menghitung hash (SHA-256) lalu di Base64 dari file PDF """
    with open(pdf_path, "rb") as f:
        pdf_data = f.read()
    digest_base64 = base64.b64encode(hashlib.sha256(pdf_data).digest()).decode('utf-8')
    return digest_base64  # Ubah ke base64 agar mudah dikirim ke API

def get_signed_hash_from_service(pdf_digest):
    """ Mengirim hash ke external service untuk ditandatangani """
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
    "nik" : "1234567890123456",
    "passphrase": "#Bsr3DeVUser.!",
    "hash": pdf_digest
    }
    response = requests.post(SIGNING_API_URL, json=payload, headers=headers)

    if response.status_code == 200:
        signed_hash = response.json().get("signature")
        return signed_hash
    else:
        raise Exception(f"Error signing hash: {response.text}")

# Path file PDF
pdf_path = "document.pdf"

# 1. Hitung hash PDF
pdf_digest = calculate_pdf_digest(pdf_path)
print("PDF Digest (SHA-256):", pdf_digest)

# 2. Kirim hash ke external service & dapatkan signed hash
signed_hash = get_signed_hash_from_service(pdf_digest)
print("Signed Hash:", signed_hash)

from dotenv import load_dotenv
from pathlib import Path
import boto3
import boto3
import os
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

test_private_key = rsa.generate_private_key(public_exponent=65537, key_size=1024)
test_public_key = test_private_key.public_key()

load_dotenv(Path(__file__).resolve().parents[3] / ".env.aws")

s3 = boto3.client("s3")

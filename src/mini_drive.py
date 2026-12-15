"""Mini Drive UMKM: upload, list by prefix, and presigned GET URL."""
from pathlib import Path
import os
import mimetypes
import boto3
from botocore.config import Config

BUCKET = os.getenv("S3_BUCKET", "umkm-tasik")
REGION = os.getenv("AWS_DEFAULT_REGION", "us-east-1")
ENDPOINT = os.getenv("S3_ENDPOINT_URL")  # Example: http://127.0.0.1:8333
PHOTO_DIR = Path(os.getenv("PHOTO_DIR", "sample_photos"))
PREFIX = "produk/"

def main():
    photos = sorted(
        p for p in PHOTO_DIR.iterdir()
        if p.is_file() and p.suffix.lower() in {".jpg", ".jpeg", ".png"}
    ) if PHOTO_DIR.exists() else []
    if len(photos) < 5:
        raise SystemExit(f"Perlu minimal 5 foto di {PHOTO_DIR}; ditemukan {len(photos)}.")

    s3 = boto3.client(
        "s3",
        endpoint_url=ENDPOINT,
        region_name=REGION,
        config=Config(signature_version="s3v4"),
    )

    # Untuk endpoint S3-compatible yang baru dan bucket belum ada.
    s3.create_bucket(Bucket=BUCKET)
    print("BUCKET CREATED:", BUCKET)

    for path in photos[:5]:
        key = f"{PREFIX}{path.name}"
        content_type = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
        s3.upload_file(
            str(path), BUCKET, key,
            ExtraArgs={"ContentType": content_type},
        )
        print("UPLOAD OK:", key)

    response = s3.list_objects_v2(Bucket=BUCKET, Prefix=PREFIX)
    objects = response.get("Contents", [])
    print(f"LIST Prefix='{PREFIX}':")
    for obj in objects:
        print(f"- {obj['Key']} ({obj['Size']} bytes)")
    if len(objects) < 5:
        raise RuntimeError(f"Diharapkan minimal 5 objek, ditemukan {len(objects)}.")

    first_key = f"{PREFIX}{photos[0].name}"
    url = s3.generate_presigned_url(
        "get_object",
        Params={"Bucket": BUCKET, "Key": first_key},
        ExpiresIn=600,
    )
    print("Presigned URL (ExpiresIn=600 detik / 10 menit):")
    print(url)

if __name__ == "__main__":
    main()

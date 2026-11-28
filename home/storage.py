"""
Minimal Django storage backend that saves uploaded media to Cloudinary.

Used only when the CLOUDINARY_URL environment variable is set (see settings.py).
The cloudinary SDK reads CLOUDINARY_URL automatically.
"""
import os
import uuid
from pathlib import PurePosixPath
from urllib.parse import unquote, urlparse

import cloudinary
import cloudinary.uploader
from django.core.files.storage import Storage
from django.utils.deconstruct import deconstructible


def _configure_cloudinary():
    """Read CLOUDINARY_URL (cloudinary://API_KEY:API_SECRET@CLOUD_NAME) explicitly,
    so it works no matter when the cloudinary package was first imported."""
    raw = os.environ.get("CLOUDINARY_URL", "").strip().strip('"').strip("'")
    if raw.startswith("CLOUDINARY_URL="):
        raw = raw[len("CLOUDINARY_URL="):]
    url = urlparse(raw)
    if url.scheme != "cloudinary" or not (url.username and url.password and url.hostname):
        raise ValueError(
            "CLOUDINARY_URL is missing or malformed. "
            "Expected cloudinary://API_KEY:API_SECRET@CLOUD_NAME"
        )
    cloudinary.config(
        cloud_name=url.hostname,
        api_key=unquote(url.username),
        api_secret=unquote(url.password),
        secure=True,
    )


@deconstructible
class CloudinaryMediaStorage(Storage):
    folder = "portfolio"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _configure_cloudinary()

    def _save(self, name, content):
        path = PurePosixPath(name)
        # e.g. "portfolio/projects/smartext-3f9a1c2b"
        public_id = f"{self.folder}/{path.parent}/{path.stem}-{uuid.uuid4().hex[:8]}".replace("/./", "/")
        content.seek(0)
        result = cloudinary.uploader.upload(content, public_id=public_id, resource_type="image")
        return result["public_id"]

    def _open(self, name, mode="rb"):
        raise NotImplementedError("Files on Cloudinary are served by URL, not opened locally.")

    def exists(self, name):
        # Every upload gets a unique suffix, so names never collide.
        return False

    def delete(self, name):
        if name:
            cloudinary.uploader.destroy(name, resource_type="image")

    def url(self, name):
        # Auto format (WebP/AVIF) + auto quality, capped at 1200px wide
        return cloudinary.CloudinaryImage(name).build_url(
            secure=True, width=1200, crop="limit", quality="auto", fetch_format="auto"
        )

    def size(self, name):
        return 0
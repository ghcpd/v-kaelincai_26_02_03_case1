"""Image processor for resume photos.

This module handles image uploads, resizing, and format conversion.
Security: Uses Pillow >= 8.3.2 to avoid CVE-2021-34552 vulnerability.
"""

import os
from io import BytesIO
from pathlib import Path
from typing import Optional, Tuple
from packaging import version

from PIL import Image
import PIL

import config


class ImageProcessor:
    """Process and validate resume photos."""

    def __init__(self):
        """Initialize the image processor."""
        self.pillow_version = PIL.__version__

    def get_pillow_version(self) -> str:
        """Return the current Pillow version."""
        return self.pillow_version

    def is_pillow_secure(self) -> bool:
        """Check if Pillow version is secure.

        Checks against CVE-2021-34552 (affects Pillow < 8.3.2)
        """
        try:
            current_version = version.parse(self.pillow_version)
            safe_version = version.parse("8.3.2")
            return current_version >= safe_version
        except Exception:
            # If version parsing fails, assume insecure
            return False

    def has_security_scanning(self) -> bool:
        """Check if dependency security scanning is enabled."""
        return config.ENABLE_SECURITY_SCAN

    def validate_file_extension(self, filename: str) -> bool:
        """Validate file extension.

        Args:
            filename: Name of the file to validate

        Returns:
            True if extension is allowed
        """
        ext = Path(filename).suffix.lower()
        return ext in config.ALLOWED_EXTENSIONS

    def process_image(
        self,
        image_path: str,
        output_path: Optional[str] = None
    ) -> Tuple[bool, str]:
        """Process an uploaded image for resume photo.

        Security: Blocks TIFF processing if Pillow version is vulnerable to CVE-2021-34552.

        Args:
            image_path: Path to input image
            output_path: Optional path for output (auto-generated if None)

        Returns:
            Tuple of (success: bool, message: str)
        """
        try:
            # Validate extension
            if not self.validate_file_extension(image_path):
                return False, "Unsupported file extension"

            # Security check: Block TIFF processing with vulnerable Pillow
            ext = Path(image_path).suffix.lower()
            if ext in [".tiff", ".tif"] and not self.is_pillow_secure():
                return False, (
                    f"SECURITY: TIFF processing blocked due to vulnerable Pillow version "
                    f"{self.pillow_version}. CVE-2021-34552 affects Pillow < 8.3.2. "
                    f"Please upgrade Pillow to >= 8.3.2 to process TIFF files."
                )

            # Open and process image
            with Image.open(image_path) as img:
                # Convert to RGB if necessary
                if img.mode not in ("RGB", "L"):
                    img = img.convert("RGB")

                # Resize to standard resume photo size
                img.thumbnail(config.OUTPUT_SIZE, Image.Resampling.LANCZOS)

                # Generate output path if not provided
                if output_path is None:
                    input_path = Path(image_path)
                    output_path = str(
                        input_path.parent / f"{input_path.stem}_processed.jpg"
                    )

                # Save processed image
                img.save(
                    output_path,
                    format=config.OUTPUT_FORMAT,
                    quality=config.OUTPUT_QUALITY,
                    optimize=True
                )

                return True, f"Image processed successfully: {output_path}"

        except Exception as e:
            return False, f"Error processing image: {str(e)}"

    def get_security_report(self) -> dict:
        """Generate a security report for the image processor."""
        vulnerabilities = []
        is_secure = self.is_pillow_secure()

        if not is_secure:
            vulnerabilities.append({
                "cve": "CVE-2021-34552",
                "description": "Buffer overflow in LibTIFF library (CVFTiffDecoder.c)",
                "severity": "High",
                "affected_versions": "< 8.3.2",
                "current_version": self.pillow_version,
                "recommendation": "Upgrade Pillow to >= 8.3.2"
            })

        recommendation = "All dependencies are secure" if is_secure else "Upgrade vulnerable dependencies immediately"

        return {
            "pillow_version": self.pillow_version,
            "is_secure": is_secure,
            "security_scanning_enabled": self.has_security_scanning(),
            "known_vulnerabilities": vulnerabilities,
            "recommendation": recommendation
        }
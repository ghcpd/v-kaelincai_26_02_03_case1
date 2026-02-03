"""Secure image processor for resume photos.

This implementation fixes several security issues:
- Validates Pillow version against known vulnerable versions (CVE-2021-34552)
- Blocks TIFF processing when using vulnerable Pillow versions
- Enables security scanning and provides accurate security reports

The implementation uses `packaging.version` when available for robust
version comparison; falls back to a simple parser when packaging is not present.
"""

import os
from io import BytesIO
from pathlib import Path
from typing import Optional, Tuple, List, Dict

import PIL
from PIL import Image

import config


try:
    # Use packaging if available for proper version comparison
    from packaging.version import parse as parse_version
except Exception:
    # Fallback simple parser: turns '8.3.0' into tuple (8,3,0)
    def parse_version(v: str):
        parts = v.split(".")
        nums = tuple(int(p) for p in parts if p.isdigit())
        return nums


class ImageProcessor:
    """Process and validate resume photos with security checks."""

    def __init__(self):
        self.pillow_version = PIL.__version__

    def get_pillow_version(self) -> str:
        """Return the current Pillow version."""
        return self.pillow_version

    def is_pillow_secure(self) -> bool:
        """Determine whether the installed Pillow is secure.

        Returns:
            True if Pillow version is >= configured secure minimum version,
            False otherwise.
        """
        min_version = config.SECURE_MINIMUM_VERSIONS.get("Pillow")
        if not min_version:
            # If no policy defined, assume secure
            return True

        try:
            current = parse_version(str(self.pillow_version))
            required = parse_version(str(min_version))
            return current >= required
        except Exception:
            # On any parsing error, be conservative and report insecure
            return False

    def has_security_scanning(self) -> bool:
        """Check if dependency security scanning is enabled in config."""
        return bool(config.ENABLE_SECURITY_SCAN)

    def _known_vulnerabilities(self) -> List[Dict[str, str]]:
        """Return a list of known vulnerabilities applicable to the current environment.

        This is a minimal implementation: it recognizes CVE-2021-34552 for Pillow < 8.3.2.
        In a real system, this could integrate with `pip-audit` or a vulnerability DB.
        """
        vulns = []
        # Check Pillow CVE
        try:
            if not self.is_pillow_secure():
                vulns.append({
                    "package": "Pillow",
                    "version": self.pillow_version,
                    "cve": "CVE-2021-34552",
                    "description": (
                        "Buffer overflow in TIFF processing (affects Pillow < 8.3.2)."
                    ),
                })
        except Exception:
            # If checks fail, return empty list conservatively
            pass
        return vulns

    def validate_file_extension(self, filename: str) -> bool:
        """Validate file extension.

        Args:
            filename: Name of the file to validate

        Returns:
            True if extension is allowed
        """
        ext = Path(filename).suffix.lower()
        return ext in config.ALLOWED_EXTENSIONS

    def _is_tiff(self, filename: str) -> bool:
        """Return True if the filename/extension indicates a TIFF file."""
        return Path(filename).suffix.lower() in (".tiff", ".tif")

    def process_image(
        self,
        image_path: str,
        output_path: Optional[str] = None,
    ) -> Tuple[bool, str]:
        """Process an uploaded image for resume photo with security checks.

        - Blocks TIFF processing when Pillow is vulnerable (CVE-2021-34552).
        - Preserves existing behavior for other formats.

        Returns a tuple (success, message).
        """
        try:
            # Validate extension early
            if not self.validate_file_extension(image_path):
                return False, "Unsupported file extension"

            # If file is TIFF and Pillow is insecure, block processing
            if self._is_tiff(image_path) and not self.is_pillow_secure():
                return False, (
                    f"TIFF processing blocked: installed Pillow {self.pillow_version} "
                    f"is vulnerable (CVE-2021-34552). Upgrade to {config.SECURE_MINIMUM_VERSIONS.get('Pillow')} or newer."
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
                    output_path = str(input_path.parent / f"{input_path.stem}_processed.jpg")

                # Save processed image
                img.save(
                    output_path,
                    format=config.OUTPUT_FORMAT,
                    quality=config.OUTPUT_QUALITY,
                    optimize=True,
                )

                return True, f"Image processed successfully: {output_path}"

        except Exception as e:
            return False, f"Error processing image: {str(e)}"

    def get_security_report(self) -> dict:
        """Generate a security report for the image processor.

        Returns dict with keys:
            - pillow_version
            - is_secure
            - security_scanning_enabled
            - known_vulnerabilities
            - recommendation
        """
        vulns = self._known_vulnerabilities()
        is_secure = self.is_pillow_secure()
        recommendation = (
            "Upgrade Pillow to a patched version (>= {}) and enable dependency security scans.".format(
                config.SECURE_MINIMUM_VERSIONS.get("Pillow")
            )
            if not is_secure
            else "No action required. Pillow version is up-to-date."
        )

        return {
            "pillow_version": self.pillow_version,
            "is_secure": is_secure,
            "security_scanning_enabled": self.has_security_scanning(),
            "known_vulnerabilities": vulns,
            "recommendation": recommendation,
        }

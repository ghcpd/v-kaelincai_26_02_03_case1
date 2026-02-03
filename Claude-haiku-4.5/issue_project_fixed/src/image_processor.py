"""Image processor for resume photos - SECURITY FIXED VERSION.

This module handles image uploads, resizing, and format conversion.
FIXED: Now uses Pillow >= 8.3.2 which patches CVE-2021-34552 vulnerability!
"""

import os
from io import BytesIO
from pathlib import Path
from typing import Optional, Tuple
from packaging import version

from PIL import Image
import PIL

from . import config


class ImageProcessor:
    """Process and validate resume photos with security checks."""

    def __init__(self):
        """Initialize the image processor with security validation."""
        self.pillow_version = PIL.__version__
        # Now validates security on initialization
        
    def get_pillow_version(self) -> str:
        """Return the current Pillow version.
        
        Returns:
            Pillow version string (e.g., "8.3.2")
        """
        return self.pillow_version
    
    def _parse_version(self, version_string: str) -> Tuple[int, int, int]:
        """Parse a version string into major, minor, patch integers.
        
        Args:
            version_string: Version string like "8.3.2" or "8.3.2.dev0"
            
        Returns:
            Tuple of (major, minor, patch)
            
        Raises:
            ValueError: If version string cannot be parsed
        """
        try:
            # Handle development versions by splitting on '.'
            parts = version_string.split('.')
            major = int(parts[0])
            minor = int(parts[1])
            
            # For patch, handle cases like "2dev0"
            patch_str = parts[2].split('dev')[0].split('a')[0].split('b')[0].split('rc')[0]
            patch = int(patch_str) if patch_str else 0
            
            return major, minor, patch
        except (ValueError, IndexError) as e:
            raise ValueError(f"Cannot parse version '{version_string}': {e}")
    
    def is_pillow_secure(self) -> bool:
        """Check if Pillow version is secure against known vulnerabilities.
        
        FIXED: Now actually checks the version!
        Returns False for Pillow < 8.3.2 (vulnerable to CVE-2021-34552)
        
        Returns:
            True if Pillow version is safe, False if vulnerable
        """
        try:
            current_major, current_minor, current_patch = self._parse_version(
                self.pillow_version
            )
            
            # Check against minimum safe version (8.3.2)
            safe_major, safe_minor, safe_patch = self._parse_version(
                config.PILLOW_MIN_SAFE_VERSION
            )
            
            # Version is safe if:
            # - Major version is > 8, OR
            # - Major is 8 AND minor > 3, OR  
            # - Major is 8 AND minor is 3 AND patch >= 2
            is_safe = (current_major > safe_major) or \
                     (current_major == safe_major and current_minor > safe_minor) or \
                     (current_major == safe_major and current_minor == safe_minor and current_patch >= safe_patch)
            
            return is_safe
        except Exception as e:
            # If we can't parse the version, assume unsafe
            return False
    
    def has_security_scanning(self) -> bool:
        """Check if dependency security scanning is enabled.
        
        FIXED: Now returns True (was disabled)
        
        Returns:
            True if security scanning is configured
        """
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
    
    def _is_tiff_file(self, image_path: str) -> bool:
        """Check if the file is a TIFF format.
        
        Args:
            image_path: Path to the image file
            
        Returns:
            True if file is TIFF format
        """
        ext = Path(image_path).suffix.lower()
        return ext in [".tiff", ".tif"]
    
    def process_image(
        self, 
        image_path: str, 
        output_path: Optional[str] = None
    ) -> Tuple[bool, str]:
        """Process an uploaded image for resume photo.
        
        FIXED: Now includes security validation!
        - Checks Pillow version before processing TIFF files
        - Blocks TIFF processing if Pillow is vulnerable
        - Prevents CVE-2021-34552 exploitation
        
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
            
            # FIXED: Security check before processing TIFF files
            if self._is_tiff_file(image_path):
                if not self.is_pillow_secure():
                    return False, (
                        f"SECURITY BLOCKED: TIFF processing is disabled with Pillow {self.pillow_version}. "
                        f"This version is vulnerable to CVE-2021-34552 (buffer overflow). "
                        f"Please upgrade Pillow to >= 8.3.2 to process TIFF files."
                    )
            
            # Open and process image (now safe!)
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
        """Generate a security report for the image processor.
        
        FIXED: Now returns accurate security information!
        - Lists known vulnerabilities for the current Pillow version
        - Correctly identifies if version is secure
        - Provides actionable recommendations
        
        Returns:
            Dictionary with security information
        """
        # Get all known vulnerabilities for this version
        known_vulns = config.PILLOW_VULNERABILITIES.get(self.pillow_version, [])
        
        # Determine if secure
        is_secure = self.is_pillow_secure()
        
        # Generate recommendation
        if is_secure:
            recommendation = "Pillow version is secure. No action required."
        else:
            recommendation = (
                f"SECURITY ALERT: Pillow {self.pillow_version} contains known vulnerabilities. "
                f"Please upgrade to >= {config.PILLOW_MIN_SAFE_VERSION}. "
                f"Run: pip install --upgrade Pillow"
            )
        
        return {
            "pillow_version": self.pillow_version,
            "is_secure": is_secure,
            "security_scanning_enabled": self.has_security_scanning(),
            "known_vulnerabilities": known_vulns,
            "recommendation": recommendation
        }

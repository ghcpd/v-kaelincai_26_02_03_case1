"""Image processor for resume photos.

This module handles image uploads, resizing, and format conversion.
WARNING: Uses Pillow 8.3.0 which contains CVE-2021-34552 vulnerability!
"""

import os
from io import BytesIO
from pathlib import Path
from typing import Optional, Tuple

from PIL import Image
import PIL

from . import config


class ImageProcessor:
    """Process and validate resume photos."""

    def __init__(self):
        """Initialize the image processor."""
        self.pillow_version = PIL.__version__
        # ISSUE: No version check or security validation!
        
    def get_pillow_version(self) -> str:
        """Return the current Pillow version."""
        return self.pillow_version
    
    def is_pillow_secure(self) -> bool:
        """Check if Pillow version is secure.
        
        ISSUE: This method exists but always returns True!
        Should check against CVE-2021-34552 (affects Pillow < 8.3.2)
        """
        # BUG: No actual security check implemented
        return True
    
    def has_security_scanning(self) -> bool:
        """Check if dependency security scanning is enabled.
        
        ISSUE: Always returns False - no security scanning configured!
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
    
    def process_image(
        self, 
        image_path: str, 
        output_path: Optional[str] = None
    ) -> Tuple[bool, str]:
        """Process an uploaded image for resume photo.
        
        VULNERABLE: Processes TIFF files without security checks!
        The underlying Pillow 8.3.0 has CVE-2021-34552 vulnerability
        when handling specially crafted TIFF files.
        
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
            
            # ISSUE: No security check before processing!
            # Should verify Pillow version and avoid vulnerable processing
            
            # Open and process image (VULNERABLE for TIFF files)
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
        
        ISSUE: Returns incomplete/misleading information!
        """
        return {
            "pillow_version": self.pillow_version,
            "is_secure": self.is_pillow_secure(),  # BUG: Always True
            "security_scanning_enabled": self.has_security_scanning(),  # Always False
            "known_vulnerabilities": [],  # BUG: Should list CVE-2021-34552!
            "recommendation": "No issues detected"  # WRONG!
        }

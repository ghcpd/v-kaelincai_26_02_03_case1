"""Test suite for ImageProcessor.

These tests are designed to FAIL and expose the security issues
in the current implementation.
"""

import os
import sys
from pathlib import Path

import pytest
from PIL import Image

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from image_processor import ImageProcessor
from config import SUPPORTED_FORMATS


class TestSecurityIssues:
    """Tests that expose security vulnerabilities - EXPECTED TO FAIL."""
    
    @pytest.fixture
    def processor(self):
        """Create an ImageProcessor instance."""
        return ImageProcessor()
    
    @pytest.fixture
    def sample_jpeg(self, tmp_path):
        """Create a sample JPEG file for testing."""
        img_path = tmp_path / "sample.jpg"
        img = Image.new("RGB", (800, 600), color="blue")
        img.save(img_path, "JPEG")
        return str(img_path)
    
    @pytest.fixture
    def sample_tiff(self, tmp_path):
        """Create a sample TIFF file for testing."""
        img_path = tmp_path / "sample.tiff"
        img = Image.new("RGB", (800, 600), color="red")
        img.save(img_path, "TIFF")
        return str(img_path)
    
    def test_vulnerable_pillow_version(self, processor):
        """TEST FAILURE: Pillow version should be >= 8.3.2 to avoid CVE-2021-34552.
        
        Current version 8.3.0 is VULNERABLE!
        This test will FAIL to expose the security issue.
        """
        version = processor.get_pillow_version()
        
        # Parse version
        major, minor, patch = map(int, version.split('.'))
        
        # CVE-2021-34552 affects Pillow < 8.3.2
        is_safe = (major > 8) or (major == 8 and minor > 3) or \
                  (major == 8 and minor == 3 and patch >= 2)
        
        assert is_safe, (
            f"SECURITY ISSUE: Pillow version {version} is vulnerable to "
            f"CVE-2021-34552 (buffer overflow in TIFF processing). "
            f"Upgrade to >= 8.3.2"
        )
    
    def test_security_check_implementation(self, processor):
        """TEST FAILURE: Security check should detect vulnerable version.
        
        The is_pillow_secure() method incorrectly returns True!
        This test will FAIL to expose the bug.
        """
        is_secure = processor.is_pillow_secure()
        version = processor.get_pillow_version()
        
        # With version 8.3.0, this should return False
        if version == "8.3.0":
            assert is_secure is False, (
                f"SECURITY BUG: is_pillow_secure() returns True for "
                f"vulnerable version {version}. It should return False!"
            )
    
    def test_security_scanning_enabled(self, processor):
        """TEST FAILURE: Security scanning should be enabled.
        
        No dependency security scanning is configured!
        This test will FAIL to expose the missing security feature.
        """
        has_scanning = processor.has_security_scanning()
        
        assert has_scanning is True, (
            "SECURITY ISSUE: No dependency security scanning enabled! "
            "Should integrate tools like pip-audit or Safety to detect "
            "known vulnerabilities in dependencies."
        )
    
    def test_tiff_file_processing_without_validation(self, processor, sample_tiff):
        """TEST FAILURE: TIFF files should not be processed with vulnerable Pillow.
        
        Processing TIFF files with Pillow 8.3.0 is DANGEROUS due to CVE-2021-34552.
        This test will FAIL when the system processes TIFF without security checks.
        """
        # Get security report
        report = processor.get_security_report()
        
        # If Pillow is not secure, TIFF processing should be blocked
        version = processor.get_pillow_version()
        if version == "8.3.0":
            # Attempt to process TIFF
            success, message = processor.process_image(sample_tiff)
            
            # This should FAIL - we should NOT allow TIFF processing
            assert success is False, (
                f"SECURITY RISK: TIFF file was processed with vulnerable "
                f"Pillow {version}! Should reject TIFF files or upgrade Pillow "
                f"to fix CVE-2021-34552 (buffer overflow vulnerability)."
            )
    
    def test_security_report_accuracy(self, processor):
        """TEST FAILURE: Security report should accurately identify vulnerabilities.
        
        The security report incorrectly shows no vulnerabilities!
        This test will FAIL to expose the misleading report.
        """
        report = processor.get_security_report()
        
        # With Pillow 8.3.0, there should be known vulnerabilities
        version = report["pillow_version"]
        if version == "8.3.0":
            assert len(report["known_vulnerabilities"]) > 0, (
                f"SECURITY BUG: Security report for Pillow {version} shows "
                f"no known vulnerabilities, but CVE-2021-34552 exists! "
                f"The report is misleading and gives false sense of security."
            )
            
            assert report["is_secure"] is False, (
                f"SECURITY BUG: Report claims Pillow {version} is secure, "
                f"but it contains CVE-2021-34552 vulnerability!"
            )
            
            assert "CVE-2021-34552" in str(report["known_vulnerabilities"]), (
                f"SECURITY BUG: Report should list CVE-2021-34552 for "
                f"Pillow {version}"
            )


class TestBasicFunctionality:
    """Tests for basic functionality - these should PASS."""
    
    @pytest.fixture
    def processor(self):
        """Create an ImageProcessor instance."""
        return ImageProcessor()
    
    @pytest.fixture
    def sample_jpeg(self, tmp_path):
        """Create a sample JPEG file for testing."""
        img_path = tmp_path / "sample.jpg"
        img = Image.new("RGB", (800, 600), color="blue")
        img.save(img_path, "JPEG")
        return str(img_path)
    
    def test_processor_initialization(self, processor):
        """Test that processor initializes correctly."""
        assert processor is not None
        assert processor.get_pillow_version() is not None
    
    def test_file_extension_validation(self, processor):
        """Test file extension validation."""
        assert processor.validate_file_extension("photo.jpg") is True
        assert processor.validate_file_extension("photo.jpeg") is True
        assert processor.validate_file_extension("photo.png") is True
        assert processor.validate_file_extension("photo.tiff") is True
        assert processor.validate_file_extension("photo.exe") is False
        assert processor.validate_file_extension("photo.pdf") is False
    
    def test_jpeg_processing(self, processor, sample_jpeg, tmp_path):
        """Test basic JPEG processing - should work."""
        output_path = tmp_path / "output.jpg"
        success, message = processor.process_image(sample_jpeg, str(output_path))
        
        assert success is True, f"JPEG processing failed: {message}"
        assert output_path.exists(), "Output file was not created"

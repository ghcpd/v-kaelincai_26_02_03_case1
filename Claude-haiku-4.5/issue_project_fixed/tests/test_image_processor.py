import os
import sys
from pathlib import Path
import pytest
from PIL import Image

# Add parent to path to import src as a package
sys.path.insert(0, str(Path(__file__).parent.parent))
from src.image_processor import ImageProcessor
from src.config import SUPPORTED_FORMATS

class TestSecurityIssues:
    @pytest.fixture
    def processor(self):
        return ImageProcessor()
    
    @pytest.fixture
    def sample_jpeg(self, tmp_path):
        img_path = tmp_path / "sample.jpg"
        img = Image.new("RGB", (800, 600), color="blue")
        img.save(img_path, "JPEG")
        return str(img_path)
    
    @pytest.fixture
    def sample_tiff(self, tmp_path):
        img_path = tmp_path / "sample.tiff"
        img = Image.new("RGB", (800, 600), color="red")
        img.save(img_path, "TIFF")
        return str(img_path)
    
    def test_vulnerable_pillow_version(self, processor):
        version = processor.get_pillow_version()
        major, minor, patch = processor._parse_version(version)
        is_safe = (major > 8) or (major == 8 and minor > 3) or (major == 8 and minor == 3 and patch >= 2)
        assert is_safe, f"Pillow {version} is vulnerable to CVE-2021-34552"
    
    def test_security_check_implementation(self, processor):
        is_secure = processor.is_pillow_secure()
        version = processor.get_pillow_version()
        major, minor, patch = processor._parse_version(version)
        if (major > 8) or (major == 8 and minor > 3) or (major == 8 and minor == 3 and patch >= 2):
            assert is_secure is True, f"is_pillow_secure() should return True for safe version {version}"
        else:
            assert is_secure is False, f"is_pillow_secure() should return False for vulnerable version {version}"
    
    def test_security_scanning_enabled(self, processor):
        has_scanning = processor.has_security_scanning()
        assert has_scanning is True, "Dependency security scanning should be enabled"
    
    def test_tiff_file_processing_without_validation(self, processor, sample_tiff):
        version = processor.get_pillow_version()
        if processor.is_pillow_secure():
            success, message = processor.process_image(sample_tiff)
            assert success is True, f"TIFF file processing should work with safe Pillow {version}"
        else:
            success, message = processor.process_image(sample_tiff)
            assert success is False, f"TIFF file should be blocked with vulnerable Pillow {version}"
    
    def test_security_report_accuracy(self, processor):
        report = processor.get_security_report()
        version = report["pillow_version"]
        major, minor, patch = processor._parse_version(version)
        if (major > 8) or (major == 8 and minor > 3) or (major == 8 and minor == 3 and patch >= 2):
            assert len(report["known_vulnerabilities"]) == 0, f"Pillow {version} is safe but report lists vulnerabilities"
            assert report["is_secure"] is True, f"Report should show Pillow {version} as secure"
        else:
            assert len(report["known_vulnerabilities"]) > 0, f"Pillow {version} is vulnerable but report doesn't list them"
            assert report["is_secure"] is False, f"Report should show Pillow {version} as insecure"

class TestBasicFunctionality:
    @pytest.fixture
    def processor(self):
        return ImageProcessor()
    
    @pytest.fixture
    def sample_jpeg(self, tmp_path):
        img_path = tmp_path / "sample.jpg"
        img = Image.new("RGB", (800, 600), color="blue")
        img.save(img_path, "JPEG")
        return str(img_path)
    
    def test_processor_initialization(self, processor):
        assert processor is not None
        assert processor.get_pillow_version() is not None
    
    def test_file_extension_validation(self, processor):
        assert processor.validate_file_extension("photo.jpg") is True
        assert processor.validate_file_extension("photo.jpeg") is True
        assert processor.validate_file_extension("photo.png") is True
        assert processor.validate_file_extension("photo.tiff") is True
        assert processor.validate_file_extension("photo.exe") is False
        assert processor.validate_file_extension("photo.pdf") is False
    
    def test_jpeg_processing(self, processor, sample_jpeg, tmp_path):
        output_path = tmp_path / "output.jpg"
        success, message = processor.process_image(sample_jpeg, str(output_path))
        assert success is True, f"JPEG processing failed: {message}"
        assert output_path.exists(), "Output file was not created"

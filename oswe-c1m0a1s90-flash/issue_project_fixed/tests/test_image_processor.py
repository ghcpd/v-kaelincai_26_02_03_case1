import pytest
from src.image_processor import ImageProcessor
from src.config import ENABLE_SECURITY_SCAN, VULNERABILITY_CHECK
import PIL

def test_vulnerable_pillow_version():
    proc = ImageProcessor()
    assert proc.is_pillow_secure() == (int(PIL.__version__.split('.')[0])>8 or int(PIL.__version__.split('.')[1])>=3)

def test_security_check_implementation():
    proc = ImageProcessor()
    assert isinstance(proc.is_pillow_secure(), bool)

def test_security_scanning_enabled():
    assert ENABLE_SECURITY_SCAN and VULNERABILITY_CHECK

def test_tiff_file_processing_without_validation(tmp_path):
    proc = ImageProcessor()
    tiff = tmp_path / "img.tiff"
    from PIL import Image
    img = Image.new('RGB',(1,1))
    img.save(str(tiff))
    if not proc.is_pillow_secure():
        with pytest.raises(RuntimeError):
            proc.process_image(str(tiff))
    else:
        proc.process_image(str(tiff))

def test_security_report_accuracy():
    proc = ImageProcessor()
    r = proc.get_security_report()
    if proc.is_pillow_secure():
        assert r["vulnerabilities"] == []
    else:
        assert any(v["cve"]=="CVE-2021-34552" for v in r["vulnerabilities"])
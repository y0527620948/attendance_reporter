import pytest
from src.parsing.ocr import OCRService

def test_clean_text():
    dirty_text = "  שם  העובד:   ישראל   ישראלי \r\n\r\n סטטוס: נוכח  "
    cleaned = OCRService.clean_text(dirty_text)
    
    # ווידוא שרווחים כפולים וירידות שורע מיותרות נוקו כהלכה
    assert "שם העובד: ישראל ישראלי" in cleaned
    assert "סטטוס: נוכח" in cleaned
    assert "\r" not in cleaned

from pathlib import Path


def test_saved_ocr_fixture_can_be_read_without_running_ocr():
    fixture = Path(__file__).parent / "fixtures" / "a_r_9.txt"
    text = fixture.read_text(encoding="utf-8")

    assert "02/10/2022" in text
    assert "08:00" in text    
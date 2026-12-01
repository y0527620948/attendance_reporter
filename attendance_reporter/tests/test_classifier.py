from pathlib import Path

import pytest

from src.models.enums import ReportType
from src.parsing.classifier import ReportClassifier


def test_classifier_type_a_uses_multiple_features():
    text = "100% 125% 150%"
    assert ReportClassifier.classify(text) == ReportType.TYPE_A


def test_classifier_type_b_uses_multiple_features():
    text = "מחיר לשעה סה כ לתשלום סה כ ימי עבודה לחודש"
    assert ReportClassifier.classify(text) == ReportType.TYPE_B


@pytest.mark.parametrize(
    "label",
    ["TYPE A", "סוג A", "REPORT A", "TYPE B", "סוג B", "REPORT B"],
)
def test_type_label_alone_is_not_enough(label):
    with pytest.raises(ValueError):
        ReportClassifier.classify(label)


def test_features_override_conflicting_type_label():
    text = "סוג A מחיר לשעה סה כ לתשלום סה כ ימי עבודה לחודש"
    assert ReportClassifier.classify(text) == ReportType.TYPE_B


def test_saved_report_is_classified_by_features():
    fixture = Path(__file__).parent / "fixtures" / "a_r_9.txt"
    text = fixture.read_text(encoding="utf-8")

    assert ReportClassifier.classify(text) == ReportType.TYPE_A


def test_single_feature_is_not_enough():
    with pytest.raises(ValueError):
        ReportClassifier.classify("100%")


def test_classifier_rejects_unrecognized_text():
    with pytest.raises(ValueError):
        ReportClassifier.classify("טקסט סתמי לחלוטין ללא הקשר")
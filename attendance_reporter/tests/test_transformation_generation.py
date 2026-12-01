import tempfile
import os
from datetime import date, time
from src.models.enums import ReportType, AttendanceStatus
from src.models.domain import AttendanceReport, AttendanceRow
from src.transformation.type_a_strategy import TypeATransformationStrategy
from src.generation.report_generator import ReportGenerator
from src.transformation.type_b_strategy import TypeBTransformationStrategy


def test_transformation_and_generation():
    row = AttendanceRow(
        employee_id="E1001",
        employee_name="ישראל ישראלי",
        date=date(2026, 6, 1),
        status=AttendanceStatus.PRESENT
    )
    report = AttendanceReport(
        report_id="REP-01",
        report_type=ReportType.TYPE_A,
        rows=(row,)
    )
    
    # טרנספורמציה
    strategy = TypeATransformationStrategy()
    transformed_report = strategy.transform(report)

    assert transformed_report is not report
    assert report.rows == (row,)
    assert row.notes is None
    
    assert "[Processed by TypeA Strategy]" in transformed_report.rows[0].notes
    
    # הפקת פלט
    with tempfile.NamedTemporaryFile(delete=False, mode='w', encoding='utf-8') as tmp:
        tmp_path = tmp.name
        
    try:
        ReportGenerator.generate_output(transformed_report, tmp_path)
        assert os.path.exists(tmp_path)
        with open(tmp_path, 'r', encoding='utf-8') as f:
            content = f.read()
            assert "E1001" in content
            assert "Processed by TypeA Strategy" in content
    finally:
        os.unlink(tmp_path)

def test_type_b_transformation_returns_new_report_without_mutating_original(
    monkeypatch,
):
    monkeypatch.setattr(
        "src.transformation.type_b_strategy.random.randint",
        lambda low, high: 0,
    )

    row = AttendanceRow(
        employee_id="B1001",
        employee_name="עובד לדוגמה",
        date=date(2026, 6, 1),
        status=AttendanceStatus.PRESENT,
        check_in=time(9, 0),
        check_out=time(18, 0),
    )
    report = AttendanceReport(
        report_id="REP-B-01",
        report_type=ReportType.TYPE_B,
        rows=(row,),
    )

    transformed = TypeBTransformationStrategy().transform(report)

    assert transformed is not report
    assert transformed.rows is not report.rows
    assert transformed.rows[0] is not row
    assert report.rows == (row,)
    assert row.worked_hours is None
    assert transformed.rows[0].worked_hours == 8.5
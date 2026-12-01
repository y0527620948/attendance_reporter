import pytest
from datetime import date, time
from src.models.enums import AttendanceStatus
from src.models.domain import AttendanceRow
from src.transformation.invariants import InvariantValidator

def test_valid_invariant():
    row = AttendanceRow(
        employee_id="E1001",
        employee_name="ישראל",
        date=date(2026, 6, 1),
        status=AttendanceStatus.PRESENT,
        check_in=time(8, 0),
        check_out=time(17, 0)
    )
    # לא אמור לזרוק שגיאה
    InvariantValidator.validate_row(row)
    hours = InvariantValidator.calculate_worked_hours(row.check_in, row.check_out, break_minutes=60)
    assert hours == 8.0

def test_invalid_invariant_time():
    row = AttendanceRow(
        employee_id="E1001",
        employee_name="ישראל",
        date=date(2026, 6, 1),
        status=AttendanceStatus.PRESENT,
        check_in=time(17, 0),
        check_out=time(8, 0) # יציאה לפני כניסה
    )
    with pytest.raises(ValueError):
        InvariantValidator.validate_row(row)


@pytest.mark.parametrize(
    ("check_in", "check_out"),
    [
        (time(8, 0), None),
        (None, time(17, 0)),
    ],
)
def test_rejects_row_with_only_one_time(check_in, check_out):
    row = AttendanceRow(
        employee_id="E1001",
        employee_name="ישראל",
        date=date(2026, 6, 1),
        status=AttendanceStatus.PRESENT,
        check_in=check_in,
        check_out=check_out,
    )

    with pytest.raises(ValueError):
        InvariantValidator.validate_row(row)


def test_allows_row_with_both_times_missing():
    row = AttendanceRow(
        employee_id="E1001",
        employee_name="ישראל",
        date=date(2026, 6, 1),
        status=AttendanceStatus.PRESENT,
        check_in=None,
        check_out=None,
    )

    InvariantValidator.validate_row(row)


def test_rejects_equal_times():
    row = AttendanceRow(
        employee_id="E1001",
        employee_name="ישראל",
        date=date(2026, 6, 1),
        status=AttendanceStatus.PRESENT,
        check_in=time(8, 0),
        check_out=time(8, 0),
    )

    with pytest.raises(ValueError):
        InvariantValidator.validate_row(row)        
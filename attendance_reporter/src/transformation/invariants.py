from datetime import datetime, time, date
from src.models.domain import AttendanceRow
MAX_TIME_SHIFT_MINUTES = 30

class InvariantValidator:
    """
    מחלקה לאכיפת חוקי דומיין ואינווריאנטים (Invariants) על שורות נוכחות.
    """
    @staticmethod
    def validate_row(row: AttendanceRow) -> None:
        if (row.check_in is None) != (row.check_out is None):
            raise ValueError("יש לספק גם שעת כניסה וגם שעת יציאה, או להשאיר את שתיהן ריקות.")

        if (
            row.check_in is not None
            and row.check_out is not None
            and row.check_in >= row.check_out
        ):
            raise ValueError("שעת הכניסה חייבת להיות לפני שעת היציאה.")
    @staticmethod
    def calculate_worked_hours(check_in: time, check_out: time, break_minutes: int = 0) -> float:
        if not check_in or not check_out:
            return 0.0
        in_dt = datetime.combine(date.min, check_in)
        out_dt = datetime.combine(date.min, check_out)
        diff_seconds = (out_dt - in_dt).total_seconds()
        total_minutes = (diff_seconds / 60.0) - break_minutes
        return max(0.0, round(total_minutes / 60.0, 2))
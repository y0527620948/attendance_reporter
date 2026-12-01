from datetime import datetime

from src.models.domain import AttendanceRow
from src.models.enums import AttendanceStatus, ReportType
from src.parsing.base_parser import BaseParser


class TypeAParser(BaseParser):
    REPORT_TYPE = ReportType.TYPE_A
    REPORT_ID = "REPORT-A-001"

    def _parse_rows(self, raw_lines: list[str]) -> list[AttendanceRow]:
        rows = []

        for line in raw_lines:
            if "מזהה עובד" not in line:
                continue

            fields = {}
            for part in line.split("|"):
                key, separator, value = part.partition(":")
                if separator:
                    fields[key.strip()] = value.strip()

            required_fields = ("מזהה עובד", "שם", "תאריך", "סטטוס")
            missing_fields = [
                field for field in required_fields if not fields.get(field)
            ]
            if missing_fields:
                raise ValueError(
                    "בשורת נוכחות חסרים פרטים: " + ", ".join(missing_fields)
                )

            try:
                row_date = self._parse_date(fields["תאריך"])
                status = AttendanceStatus[fields["סטטוס"].upper()]
            except (ValueError, KeyError) as error:
                raise ValueError(
                    "תאריך או סטטוס לא תקינים בשורת נוכחות."
                ) from error

            check_in_text = fields.get("כניסה")
            check_out_text = fields.get("יציאה")

            if status in (AttendanceStatus.PRESENT, AttendanceStatus.LATE):
                if not check_in_text or not check_out_text:
                    raise ValueError(
                        "בשורת נוכחות חסרה שעת כניסה או שעת יציאה."
                    )

            if bool(check_in_text) != bool(check_out_text):
                raise ValueError(
                    "יש לציין גם שעת כניסה וגם שעת יציאה, או לא לציין אף אחת."
                )

            try:
                check_in = (
                    self._parse_time(check_in_text)
                    if check_in_text
                    else None
                )
                check_out = (
                    self._parse_time(check_out_text)
                    if check_out_text
                    else None
                )
            except ValueError as error:
                raise ValueError("שעת כניסה או יציאה אינה תקינה.") from error

            if check_in and check_out and check_out <= check_in:
                raise ValueError("שעת היציאה חייבת להיות אחרי שעת הכניסה.")

            rows.append(
                AttendanceRow(
                    employee_id=fields["מזהה עובד"],
                    employee_name=fields["שם"],
                    date=row_date,
                    status=status,
                    check_in=check_in,
                    check_out=check_out,
                )
            )

        return rows
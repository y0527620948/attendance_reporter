from datetime import date, datetime

from src.models.domain import AttendanceRow
from src.models.enums import AttendanceStatus, ReportType
from src.parsing.base_parser import BaseParser


class TypeBParser(BaseParser):
    REPORT_TYPE = ReportType.TYPE_B
    REPORT_ID = "REPORT-B-001"

    def _parse_rows(self, raw_lines: list[str]) -> list[AttendanceRow]:
        rows = []

        for line in raw_lines:
            is_record = (
                "EMP-B" in line.upper()
                or "מזהה עובד B:" in line
                or "מזהה עובד:" in line
            )
            if not is_record:
                continue

            try:
                fields = {}

                for part in line.split("|"):
                    key, separator, value = part.partition(":")
                    if separator:
                        fields[key.strip()] = value.strip()

                employee_id = (
                    fields.get("מזהה עובד B")
                    or fields.get("מזהה עובד")
                )
                employee_name = fields.get("שם")
                date_text = fields.get("תאריך")
                status_text = fields.get("סטטוס")
                check_in_text = fields.get("כניסה")
                check_out_text = fields.get("יציאה")
                notes = fields.get("הערות", "")

                if not employee_id or not employee_name or not date_text or not status_text:
                    raise ValueError("חסר מזהה עובד, שם, תאריך או סטטוס.")

                report_date = self._parse_date(date_text)

                try:
                    status = AttendanceStatus[status_text.upper()]
                except KeyError as error:
                    raise ValueError(f"סטטוס לא מוכר: {status_text}") from error

                check_in = self._parse_time(check_in_text) if check_in_text else None
                check_out = self._parse_time(check_out_text) if check_out_text else None

                if bool(check_in) != bool(check_out):
                    raise ValueError("חסרה שעת כניסה או שעת יציאה.")

                if status in (AttendanceStatus.PRESENT, AttendanceStatus.LATE):
                    if check_in is None or check_out is None:
                        raise ValueError("לנוכחות חסרה שעת כניסה או שעת יציאה.")

                if check_in and check_out and check_out <= check_in:
                    raise ValueError("שעת היציאה חייבת להיות אחרי שעת הכניסה.")

                rows.append(
                    AttendanceRow(
                        employee_id=employee_id,
                        employee_name=employee_name,
                        date=report_date,
                        status=status,
                        check_in=check_in,
                        check_out=check_out,
                        notes=notes,
                    )
                )

            except ValueError as error:
                raise ValueError(
                    f"שורה לא תקינה בדוח Type B: {line}. פירוט: {error}"
                ) from error

        return rows
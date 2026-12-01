from src.models.domain import AttendanceReport


class ReportGenerator:
    """
    מחולל דוחות אחראי על יצירת קובץ פלט חדש מתוך נתוני הדוח המעובדים.
    """

    @staticmethod
    def generate_output(report: AttendanceReport, output_file_path: str) -> None:
        content = f"=== Attendance Report Output ({report.report_type.value}) ===\n"
        content += f"Report ID: {report.report_id}\n"
        content += f"Generated At: {report.generated_at}\n"
        content += f"Total Rows: {len(report.rows)}\n"
        content += "----------------------------------------\n"

        for row in report.rows:
            check_in = row.check_in.strftime("%H:%M") if row.check_in else ""
            check_out = row.check_out.strftime("%H:%M") if row.check_out else ""

            type_b_fields = ""
            if row.worked_hours is not None:
                type_b_fields = (
                    f" | Worked hours: {row.worked_hours}"
                    f" | 100%: {row.hours_100}"
                    f" | 125%: {row.hours_125}"
                    f" | 150%: {row.hours_150}"
                )

            content += (
                f"ID: {row.employee_id} | Name: {row.employee_name} | "
                f"Date: {row.date} | Status: {row.status.value} | "
                f"Check-in: {check_in} | Check-out: {check_out} | "
                f"Notes: {row.notes}{type_b_fields}\n"
            )

        with open(output_file_path, "w", encoding="utf-8") as file:
            file.write(content)
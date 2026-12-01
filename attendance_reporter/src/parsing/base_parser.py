from abc import ABC, abstractmethod
from datetime import date, datetime, time
from typing import ClassVar

from src.models.domain import AttendanceReport, AttendanceRow
from src.models.enums import ReportType


class BaseParser(ABC):
    REPORT_TYPE: ClassVar[ReportType]
    REPORT_ID: ClassVar[str]

    def parse(self, cleaned_text: str) -> AttendanceReport:
        raw_lines = self._split_into_lines(cleaned_text)
        rows = self._parse_rows(raw_lines)

        return AttendanceReport(
            report_id=self.REPORT_ID,
            report_type=self.REPORT_TYPE,
            rows=tuple(rows),
            generated_at=datetime.now().isoformat(),
        )

    @staticmethod
    def _parse_date(value: str) -> date:
        try:
            return datetime.strptime(value.strip(), "%Y-%m-%d").date()
        except ValueError as error:
            raise ValueError(f"תאריך לא תקין: {value}") from error

    @staticmethod
    def _parse_time(value: str) -> time:
        try:
            return datetime.strptime(value.strip(), "%H:%M").time()
        except ValueError as error:
            raise ValueError(f"שעה לא תקינה: {value}") from error

        
    def _split_into_lines(self, cleaned_text: str) -> list[str]:
        return [
            line.strip()
            for line in cleaned_text.splitlines()
            if line.strip()
        ]

    @abstractmethod
    def _parse_rows(self, raw_lines: list[str]) -> list[AttendanceRow]:
        pass
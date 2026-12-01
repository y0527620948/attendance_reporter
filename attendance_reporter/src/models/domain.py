from dataclasses import dataclass
from datetime import date, time
from enum import Enum, unique
from typing import Optional


@unique
class ReportType(Enum):
    TYPE_A = "TYPE_A"
    TYPE_B = "TYPE_B"


@unique
class AttendanceStatus(Enum):
    PRESENT = "PRESENT"
    ABSENT = "ABSENT"
    LATE = "LATE"
    EXCUSED = "EXCUSED"


@dataclass(frozen=True)
class AttendanceRow:
    employee_id: str
    employee_name: str
    date: date
    status: AttendanceStatus
    check_in: Optional[time] = None
    check_out: Optional[time] = None
    notes: Optional[str] = None
    worked_hours: Optional[float] = None
    hours_100: Optional[float] = None
    hours_125: Optional[float] = None
    hours_150: Optional[float] = None


@dataclass(frozen=True)
class AttendanceReport:
    report_id: str
    report_type: ReportType
    rows: tuple[AttendanceRow, ...] = ()
    generated_at: Optional[str] = None
from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusImageScanState(str, Enum):
    """The current state of vulnerability scans for the image. The scan starts as PENDING and moves through SCANNING and
    COLLECTING to COMPLETED. Image Builder sets the status to ABANDONED if the image reaches a terminal state before the
    scan finding collection completes. A scan can also end as FAILED or TIMED_OUT."""

    PENDING = "PENDING"
    SCANNING = "SCANNING"
    COLLECTING = "COLLECTING"
    COMPLETED = "COMPLETED"
    ABANDONED = "ABANDONED"
    FAILED = "FAILED"
    TIMED_OUT = "TIMED_OUT"

    __str__ = str.__str__


StatusImageScanStateOrStr: TypeAlias = Annotated[StatusImageScanState | str, open_enum_validator(StatusImageScanState)]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRegionFailure(str, Enum):
    """The failure status for the Region. Indicates whether the process failed, was canceled, or timed out."""

    FAILED = "FAILED"
    CANCELLED = "CANCELLED"
    TIMED_OUT = "TIMED_OUT"

    __str__ = str.__str__


StatusRegionFailureOrStr: TypeAlias = Annotated[StatusRegionFailure | str, open_enum_validator(StatusRegionFailure)]

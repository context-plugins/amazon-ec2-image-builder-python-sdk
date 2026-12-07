from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LastRunStatus(str, Enum):
    """The status of the last image that this pipeline built, such as BUILDING, TESTING, FAILED, or AVAILABLE."""

    PENDING = "PENDING"
    CREATING = "CREATING"
    BUILDING = "BUILDING"
    TESTING = "TESTING"
    DISTRIBUTING = "DISTRIBUTING"
    INTEGRATING = "INTEGRATING"
    AVAILABLE = "AVAILABLE"
    CANCELLED = "CANCELLED"
    FAILED = "FAILED"
    DEPRECATED = "DEPRECATED"
    DELETED = "DELETED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


LastRunStatusOrStr: TypeAlias = Annotated[LastRunStatus | str, open_enum_validator(LastRunStatus)]

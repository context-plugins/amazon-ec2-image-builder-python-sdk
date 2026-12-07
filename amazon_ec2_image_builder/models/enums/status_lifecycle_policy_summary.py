from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusLifecyclePolicySummary(str, Enum):
    """The lifecycle policy resource status."""

    DISABLED = "DISABLED"
    ENABLED = "ENABLED"

    __str__ = str.__str__


StatusLifecyclePolicySummaryOrStr: TypeAlias = Annotated[
    StatusLifecyclePolicySummary | str, open_enum_validator(StatusLifecyclePolicySummary)
]

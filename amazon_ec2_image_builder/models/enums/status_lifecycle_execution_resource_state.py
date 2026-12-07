from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusLifecycleExecutionResourceState(str, Enum):
    """The runtime status of the lifecycle action taken for the impacted resource."""

    FAILED = "FAILED"
    IN_PROGRESS = "IN_PROGRESS"
    SKIPPED = "SKIPPED"
    SUCCESS = "SUCCESS"

    __str__ = str.__str__


StatusLifecycleExecutionResourceStateOrStr: TypeAlias = Annotated[
    StatusLifecycleExecutionResourceState | str, open_enum_validator(StatusLifecycleExecutionResourceState)
]

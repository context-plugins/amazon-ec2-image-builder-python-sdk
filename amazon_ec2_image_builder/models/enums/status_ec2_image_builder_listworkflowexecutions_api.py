from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEc2ImageBuilderListworkflowexecutionsApi(str, Enum):
    """The current runtime status for this workflow."""

    PENDING = "PENDING"
    SKIPPED = "SKIPPED"
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    ROLLBACK_IN_PROGRESS = "ROLLBACK_IN_PROGRESS"
    ROLLBACK_COMPLETED = "ROLLBACK_COMPLETED"
    CANCELLED = "CANCELLED"

    __str__ = str.__str__


StatusEc2ImageBuilderListworkflowexecutionsApiOrStr: TypeAlias = Annotated[
    StatusEc2ImageBuilderListworkflowexecutionsApi | str,
    open_enum_validator(StatusEc2ImageBuilderListworkflowexecutionsApi),
]

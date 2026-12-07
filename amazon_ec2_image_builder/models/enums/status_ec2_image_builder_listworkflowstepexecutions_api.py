from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEc2ImageBuilderListworkflowstepexecutionsApi(str, Enum):
    """Runtime status for the workflow step."""

    PENDING = "PENDING"
    SKIPPED = "SKIPPED"
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"

    __str__ = str.__str__


StatusEc2ImageBuilderListworkflowstepexecutionsApiOrStr: TypeAlias = Annotated[
    StatusEc2ImageBuilderListworkflowstepexecutionsApi | str,
    open_enum_validator(StatusEc2ImageBuilderListworkflowstepexecutionsApi),
]

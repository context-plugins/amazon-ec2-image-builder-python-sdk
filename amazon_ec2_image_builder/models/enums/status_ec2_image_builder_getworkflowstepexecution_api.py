from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEc2ImageBuilderGetworkflowstepexecutionApi(str, Enum):
    """The current status for the specified runtime instance of the workflow step."""

    PENDING = "PENDING"
    SKIPPED = "SKIPPED"
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"

    __str__ = str.__str__


StatusEc2ImageBuilderGetworkflowstepexecutionApiOrStr: TypeAlias = Annotated[
    StatusEc2ImageBuilderGetworkflowstepexecutionApi | str,
    open_enum_validator(StatusEc2ImageBuilderGetworkflowstepexecutionApi),
]

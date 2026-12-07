from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEc2ImageBuilderGetworkflowexecutionApi(str, Enum):
    """The current runtime status for the specified runtime instance of the workflow. COMPLETED, FAILED,
    ROLLBACK_COMPLETED, CANCELLED, and SKIPPED are terminal states."""

    PENDING = "PENDING"
    SKIPPED = "SKIPPED"
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    ROLLBACK_IN_PROGRESS = "ROLLBACK_IN_PROGRESS"
    ROLLBACK_COMPLETED = "ROLLBACK_COMPLETED"
    CANCELLED = "CANCELLED"

    __str__ = str.__str__


StatusEc2ImageBuilderGetworkflowexecutionApiOrStr: TypeAlias = Annotated[
    StatusEc2ImageBuilderGetworkflowexecutionApi | str,
    open_enum_validator(StatusEc2ImageBuilderGetworkflowexecutionApi),
]

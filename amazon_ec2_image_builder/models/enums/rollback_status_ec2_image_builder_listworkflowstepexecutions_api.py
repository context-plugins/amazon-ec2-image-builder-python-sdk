from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RollbackStatusEc2ImageBuilderListworkflowstepexecutionsApi(str, Enum):
    """Reports on the rollback status of the step, if applicable."""

    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    SKIPPED = "SKIPPED"
    FAILED = "FAILED"

    __str__ = str.__str__


RollbackStatusEc2ImageBuilderListworkflowstepexecutionsApiOrStr: TypeAlias = Annotated[
    RollbackStatusEc2ImageBuilderListworkflowstepexecutionsApi | str,
    open_enum_validator(RollbackStatusEc2ImageBuilderListworkflowstepexecutionsApi),
]

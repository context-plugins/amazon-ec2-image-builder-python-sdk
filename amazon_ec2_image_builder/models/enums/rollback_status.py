from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RollbackStatus(str, Enum):
    """Reports on the rollback status of the specified runtime instance of the workflow step, if applicable. Rollback
    runs when the workflow execution fails, and undoes the work that completed steps performed."""

    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    SKIPPED = "SKIPPED"
    FAILED = "FAILED"

    __str__ = str.__str__


RollbackStatusOrStr: TypeAlias = Annotated[RollbackStatus | str, open_enum_validator(RollbackStatus)]

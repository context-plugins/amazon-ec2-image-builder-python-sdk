from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusWorkflowState(str, Enum):
    """The current state of the workflow."""

    DEPRECATED = "DEPRECATED"

    __str__ = str.__str__


StatusWorkflowStateOrStr: TypeAlias = Annotated[StatusWorkflowState | str, open_enum_validator(StatusWorkflowState)]

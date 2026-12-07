from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Action(str, Enum):
    """The action to perform on the paused workflow step. RESUME completes the waiting step, and the workflow continues.
    STOP fails the step, and the step's onFailure setting determines whether the workflow continues or aborts. The
    workflow step must be in a waiting state to accept an action. The request fails if the step has already timed out or
    been actioned."""

    RESUME = "RESUME"
    STOP = "STOP"

    __str__ = str.__str__


ActionOrStr: TypeAlias = Annotated[Action | str, open_enum_validator(Action)]

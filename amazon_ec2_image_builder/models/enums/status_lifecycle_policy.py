from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusLifecyclePolicy(str, Enum):
    """Indicates whether the lifecycle policy resource is enabled. Only enabled policies run on their schedule.
    Disabling or deleting a policy removes its schedule and cancels any in-flight lifecycle execution."""

    DISABLED = "DISABLED"
    ENABLED = "ENABLED"

    __str__ = str.__str__


StatusLifecyclePolicyOrStr: TypeAlias = Annotated[
    StatusLifecyclePolicy | str, open_enum_validator(StatusLifecyclePolicy)
]

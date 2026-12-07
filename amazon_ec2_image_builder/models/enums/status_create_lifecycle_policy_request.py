from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCreateLifecyclePolicyRequest(str, Enum):
    """Indicates whether the lifecycle policy resource is enabled. If you don't specify a status, it defaults to
    ENABLED. Only enabled policies run on their schedule."""

    DISABLED = "DISABLED"
    ENABLED = "ENABLED"

    __str__ = str.__str__


StatusCreateLifecyclePolicyRequestOrStr: TypeAlias = Annotated[
    StatusCreateLifecyclePolicyRequest | str, open_enum_validator(StatusCreateLifecyclePolicyRequest)
]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateLifecyclePolicyRequest(str, Enum):
    """Indicates whether the lifecycle policy resource is enabled. Defaults to ENABLED when omitted, so updating a
    disabled policy without setting this property re-enables it."""

    DISABLED = "DISABLED"
    ENABLED = "ENABLED"

    __str__ = str.__str__


StatusUpdateLifecyclePolicyRequestOrStr: TypeAlias = Annotated[
    StatusUpdateLifecyclePolicyRequest | str, open_enum_validator(StatusUpdateLifecyclePolicyRequest)
]

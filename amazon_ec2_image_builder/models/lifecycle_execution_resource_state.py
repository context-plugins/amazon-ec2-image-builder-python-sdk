from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_lifecycle_execution_resource_state import StatusLifecycleExecutionResourceStateOrStr


class LifecycleExecutionResourceState(SdkBaseModel):
    status: Optional[StatusLifecycleExecutionResourceStateOrStr] = UNSET
    """The runtime status of the lifecycle action taken for the impacted resource."""

    reason: Optional[str] = UNSET
    """Messaging that clarifies the reason for the assigned status."""


class LifecycleExecutionResourceStateDict(TypedDict):
    status: NotRequired[StatusLifecycleExecutionResourceStateOrStr]
    reason: NotRequired[str]

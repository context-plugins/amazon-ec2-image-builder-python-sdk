from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_ec2_image_builder_operations_api import StatusEc2ImageBuilderOperationsApiOrStr


class LifecycleExecutionState(SdkBaseModel):
    status: Optional[StatusEc2ImageBuilderOperationsApiOrStr] = UNSET
    """The runtime status of the lifecycle execution."""

    reason: Optional[str] = UNSET
    """The reason for the current status."""


class LifecycleExecutionStateDict(TypedDict):
    status: NotRequired[StatusEc2ImageBuilderOperationsApiOrStr]
    reason: NotRequired[str]

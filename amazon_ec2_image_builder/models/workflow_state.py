from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_workflow_state import StatusWorkflowStateOrStr


class WorkflowState(SdkBaseModel):
    status: Optional[StatusWorkflowStateOrStr] = UNSET
    """The current state of the workflow."""

    reason: Optional[str] = UNSET
    """Describes how or why the workflow changed state."""


class WorkflowStateDict(TypedDict):
    status: NotRequired[StatusWorkflowStateOrStr]
    reason: NotRequired[str]

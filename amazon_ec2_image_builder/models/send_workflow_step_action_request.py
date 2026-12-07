from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action import ActionOrStr


class SendWorkflowStepActionRequest(SdkBaseModel):
    step_execution_id: str = Field(alias="stepExecutionId")
    """Uniquely identifies the waiting workflow step that you send the action to. To get this identifier, call
    ListWaitingWorkflowSteps."""

    image_build_version_arn: str = Field(alias="imageBuildVersionArn")
    """The Amazon Resource Name (ARN) of the image build version associated with the workflow step execution. This value
    must match the image that owns the waiting step. If the ARN does not correspond to the image running the workflow,
    then the request fails with a validation error."""

    action: ActionOrStr
    """The action to perform on the paused workflow step. RESUME completes the waiting step, and the workflow continues.
    STOP fails the step, and the step's onFailure setting determines whether the workflow continues or aborts. The
    workflow step must be in a waiting state to accept an action. The request fails if the step has already timed out or
    been actioned."""

    reason: Optional[str] = UNSET
    """The reason for the action. This value is stored with the step execution record and is accessible in subsequent
    workflow steps via step output references."""

    client_token: str = Field(alias="clientToken")
    """A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you
    retry a request with the same client token, Image Builder returns the original response without running the
    operation again. For more information, see Ensuring idempotency in the Amazon EC2 API Reference."""


class SendWorkflowStepActionRequestDict(TypedDict):
    step_execution_id: str
    image_build_version_arn: str
    action: ActionOrStr
    reason: NotRequired[str]
    client_token: str

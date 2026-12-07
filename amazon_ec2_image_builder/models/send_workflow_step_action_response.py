from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SendWorkflowStepActionResponse(SdkBaseModel):
    step_execution_id: Optional[str] = Field(default=UNSET, alias="stepExecutionId")
    """The unique identifier for the workflow step that received the action, as specified in the request."""

    image_build_version_arn: Optional[str] = Field(default=UNSET, alias="imageBuildVersionArn")
    """The Amazon Resource Name (ARN) of the image build version that received the action request."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """The client token that uniquely identifies the request."""


class SendWorkflowStepActionResponseDict(TypedDict):
    step_execution_id: NotRequired[str]
    image_build_version_arn: NotRequired[str]
    client_token: NotRequired[str]

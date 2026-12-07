from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteWorkflowResponse(SdkBaseModel):
    workflow_build_version_arn: Optional[str] = Field(default=UNSET, alias="workflowBuildVersionArn")
    """The Amazon Resource Name (ARN) of the workflow resource that this request deleted."""


class DeleteWorkflowResponseDict(TypedDict):
    workflow_build_version_arn: NotRequired[str]

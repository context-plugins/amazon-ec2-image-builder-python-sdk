from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WorkflowStepExecution(SdkBaseModel):
    step_execution_id: Optional[str] = Field(default=UNSET, alias="stepExecutionId")
    """Uniquely identifies the workflow step that ran for the associated image build version."""

    image_build_version_arn: Optional[str] = Field(default=UNSET, alias="imageBuildVersionArn")
    """The Amazon Resource Name (ARN) of the image build version that ran the workflow."""

    workflow_execution_id: Optional[str] = Field(default=UNSET, alias="workflowExecutionId")
    """Uniquely identifies the runtime instance of the workflow that contains the workflow step that ran for the
    associated image build version."""

    workflow_build_version_arn: Optional[str] = Field(default=UNSET, alias="workflowBuildVersionArn")
    """The Amazon Resource Name (ARN) of the workflow resource that ran."""

    name: Optional[str] = UNSET
    """The name of the workflow step."""

    action: Optional[str] = UNSET
    """The name of the step action."""

    start_time: Optional[str] = Field(default=UNSET, alias="startTime")
    """The timestamp when the workflow step started."""


class WorkflowStepExecutionDict(TypedDict):
    step_execution_id: NotRequired[str]
    image_build_version_arn: NotRequired[str]
    workflow_execution_id: NotRequired[str]
    workflow_build_version_arn: NotRequired[str]
    name: NotRequired[str]
    action: NotRequired[str]
    start_time: NotRequired[str]

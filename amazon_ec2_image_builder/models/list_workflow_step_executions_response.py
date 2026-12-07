from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .workflow_step_metadata import WorkflowStepMetadata, WorkflowStepMetadataDict


class ListWorkflowStepExecutionsResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    steps: Optional[list[WorkflowStepMetadata]] = UNSET
    """Contains an array of runtime details that represents each step in this runtime instance of the workflow."""

    workflow_build_version_arn: Optional[str] = Field(default=UNSET, alias="workflowBuildVersionArn")
    """The build version Amazon Resource Name (ARN) for the Image Builder workflow resource that defines the steps for
    this runtime instance of the workflow."""

    workflow_execution_id: Optional[str] = Field(default=UNSET, alias="workflowExecutionId")
    """The unique identifier that Image Builder assigned to keep track of runtime details when it ran the workflow."""

    image_build_version_arn: Optional[str] = Field(default=UNSET, alias="imageBuildVersionArn")
    """The image build version resource Amazon Resource Name (ARN) that's associated with the specified runtime instance
    of the workflow."""

    message: Optional[str] = UNSET
    """The output message from the list action, if applicable."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token used for paginated responses. When this field isn't empty, there are additional elements that the
    service hasn't included in this request. Use this token with the next request to retrieve additional objects."""


class ListWorkflowStepExecutionsResponseDict(TypedDict):
    request_id: NotRequired[str]
    steps: NotRequired[list[WorkflowStepMetadataDict]]
    workflow_build_version_arn: NotRequired[str]
    workflow_execution_id: NotRequired[str]
    image_build_version_arn: NotRequired[str]
    message: NotRequired[str]
    next_token: NotRequired[str]

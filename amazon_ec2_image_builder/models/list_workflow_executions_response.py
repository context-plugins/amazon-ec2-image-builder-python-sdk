from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .workflow_execution_metadata import WorkflowExecutionMetadata, WorkflowExecutionMetadataDict


class ListWorkflowExecutionsResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    workflow_executions: Optional[list[WorkflowExecutionMetadata]] = Field(default=UNSET, alias="workflowExecutions")
    """An array of runtime details that represents each time a workflow ran for the requested image build version. Image
    Builder retains workflow execution records for a limited time, so this array can be empty for older image build
    versions."""

    image_build_version_arn: Optional[str] = Field(default=UNSET, alias="imageBuildVersionArn")
    """The resource Amazon Resource Name (ARN) of the image build version for which you requested a list of workflow
    runtime details."""

    message: Optional[str] = UNSET
    """The failure reason for the image build version, if it's in a failed state. This comes from the image itself, not
    from an individual workflow, so it's available even when no workflow executions remain for the image."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token used for paginated responses. When this field isn't empty, there are additional elements that the
    service hasn't included in this request. Use this token with the next request to retrieve additional objects."""


class ListWorkflowExecutionsResponseDict(TypedDict):
    request_id: NotRequired[str]
    workflow_executions: NotRequired[list[WorkflowExecutionMetadataDict]]
    image_build_version_arn: NotRequired[str]
    message: NotRequired[str]
    next_token: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .workflow_summary import WorkflowSummary, WorkflowSummaryDict


class ListWorkflowBuildVersionsResponse(SdkBaseModel):
    workflow_summary_list: Optional[list[WorkflowSummary]] = Field(default=UNSET, alias="workflowSummaryList")
    """A list that contains metadata for the build versions of the workflow resource specified in the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token used for paginated responses. When this field isn't empty, there are additional elements that the
    service hasn't included in this request. Use this token with the next request to retrieve additional objects."""


class ListWorkflowBuildVersionsResponseDict(TypedDict):
    workflow_summary_list: NotRequired[list[WorkflowSummaryDict]]
    next_token: NotRequired[str]

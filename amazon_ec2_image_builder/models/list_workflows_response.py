from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .workflow_version import WorkflowVersion, WorkflowVersionDict


class ListWorkflowsResponse(SdkBaseModel):
    workflow_version_list: Optional[list[WorkflowVersion]] = Field(default=UNSET, alias="workflowVersionList")
    """A list of workflow versions that match the request criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token used for paginated responses. When this field isn't empty, there are additional elements that the
    service hasn't included in this request. Use this token with the next request to retrieve additional objects."""


class ListWorkflowsResponseDict(TypedDict):
    workflow_version_list: NotRequired[list[WorkflowVersionDict]]
    next_token: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListWorkflowStepExecutionsRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up
    to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the
    maximum, with a nextToken to continue paging."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to specify where to start paginating. Use the nextToken value from a previously truncated response."""

    workflow_execution_id: str = Field(alias="workflowExecutionId")
    """The unique identifier that Image Builder assigned to keep track of runtime details when it ran the workflow."""


class ListWorkflowStepExecutionsRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    workflow_execution_id: str

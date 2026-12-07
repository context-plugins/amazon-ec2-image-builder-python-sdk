from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListWorkflowBuildVersionsRequest(SdkBaseModel):
    workflow_version_arn: Optional[str] = Field(default=UNSET, alias="workflowVersionArn")
    """The Amazon Resource Name (ARN) of the workflow resource for which to get a list of build versions. The version
    segments can contain wildcards (x) to match multiple versions of the workflow. If you don't specify an ARN, the
    response lists build versions for all of the workflows in your account."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up
    to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the
    maximum, with a nextToken to continue paging."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to specify where to start paginating. Use the nextToken value from a previously truncated response."""


class ListWorkflowBuildVersionsRequestDict(TypedDict):
    workflow_version_arn: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]

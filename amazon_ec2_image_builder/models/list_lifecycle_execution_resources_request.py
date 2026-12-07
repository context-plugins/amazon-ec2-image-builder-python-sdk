from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListLifecycleExecutionResourcesRequest(SdkBaseModel):
    lifecycle_execution_id: str = Field(alias="lifecycleExecutionId")
    """The unique identifier for a runtime instance of the lifecycle policy."""

    parent_resource_id: Optional[str] = Field(default=UNSET, alias="parentResourceId")
    """The Amazon Resource Name (ARN) of an image build version to get the output resources for, such as AMIs or
    container images in Amazon ECR. You can get this value from the resourceId in the top-level response. If you leave
    this property empty, the response lists the Image Builder resources that the lifecycle execution identified for
    lifecycle actions. If the image build version that you specify in parentResourceId wasn't part of this lifecycle
    execution, the response contains an empty list."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up
    to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the
    maximum, with a nextToken to continue paging."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to specify where to start paginating. Use the nextToken value from a previously truncated response."""


class ListLifecycleExecutionResourcesRequestDict(TypedDict):
    lifecycle_execution_id: str
    parent_resource_id: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]

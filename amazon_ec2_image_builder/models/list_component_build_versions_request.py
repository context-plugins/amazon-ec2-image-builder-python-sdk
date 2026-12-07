from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListComponentBuildVersionsRequest(SdkBaseModel):
    component_version_arn: Optional[str] = Field(default=UNSET, alias="componentVersionArn")
    """The component version ARN whose build versions you want to list. The ARN must specify an exact version, without a
    build number suffix. If you don't specify an ARN, Image Builder returns build versions for the components that your
    account owns."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up
    to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the
    maximum, with a nextToken to continue paging."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to specify where to start paginating. Use the nextToken value from a previously truncated response."""


class ListComponentBuildVersionsRequestDict(TypedDict):
    component_version_arn: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]

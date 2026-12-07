from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.owner_ec2_image_builder_operations_api import OwnerEc2ImageBuilderOperationsApiOrStr
from .filter import Filter, FilterDict


class ListWorkflowsRequest(SdkBaseModel):
    owner: Optional[OwnerEc2ImageBuilderOperationsApiOrStr] = UNSET
    """Filters results based on the workflow owner. By default, this request returns the workflows that your account
    owns (Self). Specify Amazon to list the workflows that Image Builder manages. Image Builder rejects the Shared and
    ThirdParty owner values for workflows, and AWSMarketplace returns no results."""

    filters: Optional[list[Filter]] = UNSET
    """Filters to narrow the list of workflows. You can filter on name, version, description, and type."""

    by_name: Optional[bool] = Field(default=UNSET, alias="byName")
    """Specifies whether to return one entry per workflow name, with all versions of each workflow aggregated. Defaults
    to false, which returns one entry per workflow version. You can't combine this option with the version filter."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up
    to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the
    maximum, with a nextToken to continue paging."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to specify where to start paginating. Use the nextToken value from a previously truncated response."""


class ListWorkflowsRequestDict(TypedDict):
    owner: NotRequired[OwnerEc2ImageBuilderOperationsApiOrStr]
    filters: NotRequired[list[FilterDict]]
    by_name: NotRequired[bool]
    max_results: NotRequired[int]
    next_token: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.owner import OwnerOrStr
from .filter import Filter, FilterDict


class ListComponentsRequest(SdkBaseModel):
    owner: Optional[OwnerOrStr] = UNSET
    """Filters results based on the type of owner for the component. By default, this request returns a list of
    components that your account owns. To see results for other types of owners, you can specify components that Amazon
    manages, components from the Amazon Web Services Marketplace, third party components, or components that other
    accounts have shared with you."""

    filters: Optional[list[Filter]] = UNSET
    """Use the following filters to streamline results: description name platform productCodes status supportedOsVersion
    type version"""

    by_name: Optional[bool] = Field(default=UNSET, alias="byName")
    """Specifies whether to return one entry per component name, with all versions of each component aggregated.
    Defaults to false, which returns one entry per component version. You can't combine this option with the version
    filter."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up
    to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the
    maximum, with a nextToken to continue paging."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to specify where to start paginating. Use the nextToken value from a previously truncated response."""


class ListComponentsRequestDict(TypedDict):
    owner: NotRequired[OwnerOrStr]
    filters: NotRequired[list[FilterDict]]
    by_name: NotRequired[bool]
    max_results: NotRequired[int]
    next_token: NotRequired[str]

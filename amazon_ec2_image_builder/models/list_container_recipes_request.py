from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.owner_ec2_image_builder_listcontainerrecipes_api import OwnerEc2ImageBuilderListcontainerrecipesApiOrStr
from .filter import Filter, FilterDict


class ListContainerRecipesRequest(SdkBaseModel):
    owner: Optional[OwnerEc2ImageBuilderListcontainerrecipesApiOrStr] = UNSET
    """Returns container recipes belonging to the specified owner, that have been shared with you. You can omit this
    field to return container recipes belonging to your account. For container recipes, the valid owner values are Self,
    Shared, and Amazon."""

    filters: Optional[list[Filter]] = UNSET
    """Use the following filters to streamline results: containerType name parentImage platform"""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up
    to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the
    maximum, with a nextToken to continue paging."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to specify where to start paginating. Use the nextToken value from a previously truncated response."""


class ListContainerRecipesRequestDict(TypedDict):
    owner: NotRequired[OwnerEc2ImageBuilderListcontainerrecipesApiOrStr]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]

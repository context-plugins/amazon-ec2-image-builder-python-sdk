from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.owner_ec2_image_builder_listimagerecipes_api import OwnerEc2ImageBuilderListimagerecipesApiOrStr
from .filter import Filter, FilterDict


class ListImageRecipesRequest(SdkBaseModel):
    owner: Optional[OwnerEc2ImageBuilderListimagerecipesApiOrStr] = UNSET
    """You can specify the recipe owner to filter results by that owner. By default, this request will only show image
    recipes owned by your account. To filter by a different owner, specify one of the Valid Values that are listed for
    this parameter."""

    filters: Optional[list[Filter]] = UNSET
    """Use the following filters to streamline results: name parentImage platform"""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up
    to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the
    maximum, with a nextToken to continue paging."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to specify where to start paginating. Use the nextToken value from a previously truncated response."""


class ListImageRecipesRequestDict(TypedDict):
    owner: NotRequired[OwnerEc2ImageBuilderListimagerecipesApiOrStr]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]

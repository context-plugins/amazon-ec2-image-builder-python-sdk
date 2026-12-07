from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.owner_ec2_image_builder_list_images_api import OwnerEc2ImageBuilderListImagesApiOrStr
from .filter import Filter, FilterDict


class ListImagesRequest(SdkBaseModel):
    owner: Optional[OwnerEc2ImageBuilderListImagesApiOrStr] = UNSET
    """Filters the list to images owned by you, by Amazon, or shared with you by other accounts. By default, only your
    account's images are returned."""

    filters: Optional[list[Filter]] = UNSET
    """Use the following filters to streamline results: name osVersion platform type version"""

    by_name: Optional[bool] = Field(default=UNSET, alias="byName")
    """Specifies whether to return one entry per image name, with all versions of each image aggregated. Defaults to
    false, which returns one entry per image version. You can't combine this option with the version filter."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up
    to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the
    maximum, with a nextToken to continue paging."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to specify where to start paginating. Use the nextToken value from a previously truncated response."""

    include_deprecated: Optional[bool] = Field(default=UNSET, alias="includeDeprecated")
    """Specifies whether to include deprecated Amazon-managed images in the results. Deprecated images that you own are
    always returned. Defaults to false."""


class ListImagesRequestDict(TypedDict):
    owner: NotRequired[OwnerEc2ImageBuilderListImagesApiOrStr]
    filters: NotRequired[list[FilterDict]]
    by_name: NotRequired[bool]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    include_deprecated: NotRequired[bool]

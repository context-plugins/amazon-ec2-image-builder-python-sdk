from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ListImageBuildVersionsRequest(SdkBaseModel):
    image_version_arn: Optional[str] = Field(default=UNSET, alias="imageVersionArn")
    """The Amazon Resource Name (ARN) of the image version whose build versions you want to retrieve. The ARN must
    specify an exact version (..) - wildcards aren't allowed. This parameter is optional. If you don't specify it, Image
    Builder returns build versions for all of the images in your account."""

    filters: Optional[list[Filter]] = UNSET
    """Use the following filters to streamline results: name osVersion platform type version"""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up
    to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the
    maximum, with a nextToken to continue paging."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to specify where to start paginating. Use the nextToken value from a previously truncated response."""


class ListImageBuildVersionsRequestDict(TypedDict):
    image_version_arn: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]

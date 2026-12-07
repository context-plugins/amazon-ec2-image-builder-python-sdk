from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListImagePackagesRequest(SdkBaseModel):
    image_build_version_arn: str = Field(alias="imageBuildVersionArn")
    """The Amazon Resource Name (ARN) of the image build version whose packages you want to list. The value must be a
    full build version ARN."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up
    to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the
    maximum, with a nextToken to continue paging."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to specify where to start paginating. Use the nextToken value from a previously truncated response."""


class ListImagePackagesRequestDict(TypedDict):
    image_build_version_arn: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]

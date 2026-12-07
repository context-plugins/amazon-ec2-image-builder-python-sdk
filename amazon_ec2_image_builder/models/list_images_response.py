from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_version import ImageVersion, ImageVersionDict


class ListImagesResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    image_version_list: Optional[list[ImageVersion]] = Field(default=UNSET, alias="imageVersionList")
    """The list of image semantic versions. The semantic version has four nodes: ../. You can assign values for the
    first three, and can filter on all of them. Filtering: You can use wildcards (x) to specify the most recent versions
    or nodes when selecting the base image or components for your recipe. When you use a wildcard in any node, all nodes
    to the right of the first wildcard must also be wildcards."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token used for paginated responses. When this field isn't empty, there are additional elements that the
    service hasn't included in this request. Use this token with the next request to retrieve additional objects."""


class ListImagesResponseDict(TypedDict):
    request_id: NotRequired[str]
    image_version_list: NotRequired[list[ImageVersionDict]]
    next_token: NotRequired[str]

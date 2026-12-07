from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_package import ImagePackage, ImagePackageDict


class ListImagePackagesResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    image_package_list: Optional[list[ImagePackage]] = Field(default=UNSET, alias="imagePackageList")
    """The list of Image Packages returned in the response."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token used for paginated responses. When this field isn't empty, there are additional elements that the
    service hasn't included in this request. Use this token with the next request to retrieve additional objects."""


class ListImagePackagesResponseDict(TypedDict):
    request_id: NotRequired[str]
    image_package_list: NotRequired[list[ImagePackageDict]]
    next_token: NotRequired[str]

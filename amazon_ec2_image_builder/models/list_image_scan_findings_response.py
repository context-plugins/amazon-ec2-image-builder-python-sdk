from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_scan_finding import ImageScanFinding, ImageScanFindingDict


class ListImageScanFindingsResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    findings: Optional[list[ImageScanFinding]] = UNSET
    """The image scan findings for your account that meet your request filter criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token used for paginated responses. When this field isn't empty, there are additional elements that the
    service hasn't included in this request. Use this token with the next request to retrieve additional objects."""


class ListImageScanFindingsResponseDict(TypedDict):
    request_id: NotRequired[str]
    findings: NotRequired[list[ImageScanFindingDict]]
    next_token: NotRequired[str]

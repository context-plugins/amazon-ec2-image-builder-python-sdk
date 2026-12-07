from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_summary import ImageSummary, ImageSummaryDict


class ListImagePipelineImagesResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    image_summary_list: Optional[list[ImageSummary]] = Field(default=UNSET, alias="imageSummaryList")
    """The list of images built by this pipeline."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token used for paginated responses. When this field isn't empty, there are additional elements that the
    service hasn't included in this request. Use this token with the next request to retrieve additional objects."""


class ListImagePipelineImagesResponseDict(TypedDict):
    request_id: NotRequired[str]
    image_summary_list: NotRequired[list[ImageSummaryDict]]
    next_token: NotRequired[str]

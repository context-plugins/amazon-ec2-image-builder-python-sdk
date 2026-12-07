from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_pipeline import ImagePipeline, ImagePipelineDict


class ListImagePipelinesResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    image_pipeline_list: Optional[list[ImagePipeline]] = Field(default=UNSET, alias="imagePipelineList")
    """The list of image pipelines."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token used for paginated responses. When this field isn't empty, there are additional elements that the
    service hasn't included in this request. Use this token with the next request to retrieve additional objects."""


class ListImagePipelinesResponseDict(TypedDict):
    request_id: NotRequired[str]
    image_pipeline_list: NotRequired[list[ImagePipelineDict]]
    next_token: NotRequired[str]

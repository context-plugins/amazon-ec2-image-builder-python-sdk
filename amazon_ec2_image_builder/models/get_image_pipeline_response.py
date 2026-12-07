from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_pipeline import ImagePipeline, ImagePipelineDict


class GetImagePipelineResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    image_pipeline: Optional[ImagePipeline] = Field(default=UNSET, alias="imagePipeline")


class GetImagePipelineResponseDict(TypedDict):
    request_id: NotRequired[str]
    image_pipeline: NotRequired[ImagePipelineDict]

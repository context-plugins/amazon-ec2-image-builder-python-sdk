from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteImagePipelineResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    image_pipeline_arn: Optional[str] = Field(default=UNSET, alias="imagePipelineArn")
    """The Amazon Resource Name (ARN) of the image pipeline that was deleted."""


class DeleteImagePipelineResponseDict(TypedDict):
    request_id: NotRequired[str]
    image_pipeline_arn: NotRequired[str]

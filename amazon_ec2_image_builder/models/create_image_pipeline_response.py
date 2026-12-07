from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateImagePipelineResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """The client token that uniquely identifies the request."""

    image_pipeline_arn: Optional[str] = Field(default=UNSET, alias="imagePipelineArn")
    """The Amazon Resource Name (ARN) of the image pipeline that was created by this request."""


class CreateImagePipelineResponseDict(TypedDict):
    request_id: NotRequired[str]
    client_token: NotRequired[str]
    image_pipeline_arn: NotRequired[str]

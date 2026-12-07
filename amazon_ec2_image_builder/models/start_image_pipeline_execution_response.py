from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartImagePipelineExecutionResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """The client token that uniquely identifies the request."""

    image_build_version_arn: Optional[str] = Field(default=UNSET, alias="imageBuildVersionArn")
    """The Amazon Resource Name (ARN) of the image that the request created."""


class StartImagePipelineExecutionResponseDict(TypedDict):
    request_id: NotRequired[str]
    client_token: NotRequired[str]
    image_build_version_arn: NotRequired[str]

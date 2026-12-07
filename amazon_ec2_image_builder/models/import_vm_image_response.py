from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImportVmImageResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    image_arn: Optional[str] = Field(default=UNSET, alias="imageArn")
    """The Amazon Resource Name (ARN) of the Image Builder image resource that this request created. Image Builder
    records the AMI from the VM import task in the image's output resources after the task completes."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """The client token that uniquely identifies the request."""


class ImportVmImageResponseDict(TypedDict):
    request_id: NotRequired[str]
    image_arn: NotRequired[str]
    client_token: NotRequired[str]

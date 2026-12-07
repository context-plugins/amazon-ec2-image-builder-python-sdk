from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RetryImageResponse(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """The client token that uniquely identifies the request."""

    image_build_version_arn: Optional[str] = Field(default=UNSET, alias="imageBuildVersionArn")
    """The ARN of the image to be retried."""


class RetryImageResponseDict(TypedDict):
    client_token: NotRequired[str]
    image_build_version_arn: NotRequired[str]

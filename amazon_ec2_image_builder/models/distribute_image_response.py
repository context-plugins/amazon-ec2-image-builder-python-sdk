from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DistributeImageResponse(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """The client token that uniquely identifies the request."""

    image_build_version_arn: Optional[str] = Field(default=UNSET, alias="imageBuildVersionArn")
    """The Amazon Resource Name (ARN) of the new Image Builder image resource that this operation creates to track the
    distribution. Use this ARN with GetImage to monitor distribution progress."""


class DistributeImageResponseDict(TypedDict):
    client_token: NotRequired[str]
    image_build_version_arn: NotRequired[str]

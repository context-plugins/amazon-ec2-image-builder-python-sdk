from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CancelImageCreationRequest(SdkBaseModel):
    image_build_version_arn: str = Field(alias="imageBuildVersionArn")
    """The Amazon Resource Name (ARN) of the image that you want to cancel creation for."""

    client_token: str = Field(alias="clientToken")
    """A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you
    retry a request with the same client token, Image Builder returns the original response without running the
    operation again. For more information, see Ensuring idempotency in the Amazon EC2 API Reference."""


class CancelImageCreationRequestDict(TypedDict):
    image_build_version_arn: str
    client_token: str

from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RetryImageRequest(SdkBaseModel):
    image_build_version_arn: str = Field(alias="imageBuildVersionArn")
    """The Amazon Resource Name (ARN) of the image build version that you want to retry. The image must be in the FAILED
    or CANCELLED state."""

    client_token: str = Field(alias="clientToken")
    """A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you
    retry a request with the same client token, Image Builder returns the original response without running the
    operation again. For more information, see Ensuring idempotency in the Amazon EC2 API Reference."""


class RetryImageRequestDict(TypedDict):
    image_build_version_arn: str
    client_token: str

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartImagePipelineExecutionRequest(SdkBaseModel):
    image_pipeline_arn: str = Field(alias="imagePipelineArn")
    """The Amazon Resource Name (ARN) of the image pipeline that you want to manually invoke."""

    client_token: str = Field(alias="clientToken")
    """A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you
    retry a request with the same client token, Image Builder returns the original response without running the
    operation again. For more information, see Ensuring idempotency in the Amazon EC2 API Reference."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags for Image Builder to apply to the image resource that's created when pipeline execution starts."""


class StartImagePipelineExecutionRequestDict(TypedDict):
    image_pipeline_arn: str
    client_token: str
    tags: NotRequired[dict[str, str]]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutImagePolicyResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    image_arn: Optional[str] = Field(default=UNSET, alias="imageArn")
    """The Amazon Resource Name (ARN) of the image that this policy was applied to."""


class PutImagePolicyResponseDict(TypedDict):
    request_id: NotRequired[str]
    image_arn: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateLifecyclePolicyResponse(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """The client token that uniquely identifies the request."""

    lifecycle_policy_arn: Optional[str] = Field(default=UNSET, alias="lifecyclePolicyArn")
    """The Amazon Resource Name (ARN) of the lifecycle policy that the request created."""


class CreateLifecyclePolicyResponseDict(TypedDict):
    client_token: NotRequired[str]
    lifecycle_policy_arn: NotRequired[str]

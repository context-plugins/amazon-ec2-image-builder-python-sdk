from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateLifecyclePolicyResponse(SdkBaseModel):
    lifecycle_policy_arn: Optional[str] = Field(default=UNSET, alias="lifecyclePolicyArn")
    """The Amazon Resource Name (ARN) of the image lifecycle policy resource that was updated."""


class UpdateLifecyclePolicyResponseDict(TypedDict):
    lifecycle_policy_arn: NotRequired[str]

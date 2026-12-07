from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutComponentPolicyRequest(SdkBaseModel):
    component_arn: str = Field(alias="componentArn")
    """The Amazon Resource Name (ARN) of the component that this policy should be applied to."""

    policy: str
    """The policy to apply."""


class PutComponentPolicyRequestDict(TypedDict):
    component_arn: str
    policy: str

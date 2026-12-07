from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutComponentPolicyResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    component_arn: Optional[str] = Field(default=UNSET, alias="componentArn")
    """The Amazon Resource Name (ARN) of the component that this policy was applied to."""


class PutComponentPolicyResponseDict(TypedDict):
    request_id: NotRequired[str]
    component_arn: NotRequired[str]

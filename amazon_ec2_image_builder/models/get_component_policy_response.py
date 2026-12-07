from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetComponentPolicyResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    policy: Optional[str] = UNSET
    """The component policy."""


class GetComponentPolicyResponseDict(TypedDict):
    request_id: NotRequired[str]
    policy: NotRequired[str]

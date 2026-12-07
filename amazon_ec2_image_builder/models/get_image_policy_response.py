from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetImagePolicyResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    policy: Optional[str] = UNSET
    """The resource policy for the image, as a JSON policy document. If the image has no policy applied, the response
    contains an empty JSON object ({})."""


class GetImagePolicyResponseDict(TypedDict):
    request_id: NotRequired[str]
    policy: NotRequired[str]

from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CallRateLimitExceededExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class CallRateLimitExceededExceptionErrorDict(TypedDict):
    message: NotRequired[str]

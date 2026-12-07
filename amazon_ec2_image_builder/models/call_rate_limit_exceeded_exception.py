from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CallRateLimitExceededException(SdkBaseModel):
    message: Optional[str] = UNSET


class CallRateLimitExceededExceptionDict(TypedDict):
    message: NotRequired[str]

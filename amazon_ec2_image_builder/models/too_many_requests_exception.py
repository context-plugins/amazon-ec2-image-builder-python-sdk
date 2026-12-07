from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TooManyRequestsException(SdkBaseModel):
    message: Optional[str] = UNSET


class TooManyRequestsExceptionDict(TypedDict):
    message: NotRequired[str]

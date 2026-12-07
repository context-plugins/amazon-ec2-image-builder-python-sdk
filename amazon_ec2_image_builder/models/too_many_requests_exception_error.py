from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TooManyRequestsExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class TooManyRequestsExceptionErrorDict(TypedDict):
    message: NotRequired[str]

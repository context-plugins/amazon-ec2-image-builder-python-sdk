from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidRequestException(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidRequestExceptionDict(TypedDict):
    message: NotRequired[str]

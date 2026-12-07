from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClientExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class ClientExceptionErrorDict(TypedDict):
    message: NotRequired[str]

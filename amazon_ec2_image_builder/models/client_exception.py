from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClientException(SdkBaseModel):
    message: Optional[str] = UNSET


class ClientExceptionDict(TypedDict):
    message: NotRequired[str]

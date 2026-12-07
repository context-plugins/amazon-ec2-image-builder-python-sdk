from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceException(SdkBaseModel):
    message: Optional[str] = UNSET


class ServiceExceptionDict(TypedDict):
    message: NotRequired[str]

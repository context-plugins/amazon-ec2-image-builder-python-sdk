from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_resource_state import StatusResourceStateOrStr


class ResourceState(SdkBaseModel):
    status: Optional[StatusResourceStateOrStr] = UNSET
    """The status to which you want to move the image resource. Set the status to AVAILABLE to restore an image that's
    currently deprecated or disabled."""


class ResourceStateDict(TypedDict):
    status: NotRequired[StatusResourceStateOrStr]

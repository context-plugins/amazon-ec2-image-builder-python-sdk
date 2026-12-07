from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name import NameOrStr


class LifecycleExecutionResourceAction(SdkBaseModel):
    name: Optional[NameOrStr] = UNSET
    """The name of the lifecycle action that was identified for the resource."""

    reason: Optional[str] = UNSET
    """The reason why the lifecycle policy action is taken."""


class LifecycleExecutionResourceActionDict(TypedDict):
    name: NotRequired[NameOrStr]
    reason: NotRequired[str]

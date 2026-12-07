from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_ec2_image_builder_get_component_api import StatusEc2ImageBuilderGetComponentApiOrStr


class ComponentState(SdkBaseModel):
    status: Optional[StatusEc2ImageBuilderGetComponentApiOrStr] = UNSET
    """The current state of the component. Components with a status of DEPRECATED or DISABLED can't be added to new
    recipes."""

    reason: Optional[str] = UNSET
    """Describes how or why the component changed state."""


class ComponentStateDict(TypedDict):
    status: NotRequired[StatusEc2ImageBuilderGetComponentApiOrStr]
    reason: NotRequired[str]

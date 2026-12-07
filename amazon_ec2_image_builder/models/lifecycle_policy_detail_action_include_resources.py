from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LifecyclePolicyDetailActionIncludeResources(SdkBaseModel):
    amis: Optional[bool] = UNSET
    """Specifies whether the lifecycle action should apply to distributed AMIs."""

    snapshots: Optional[bool] = UNSET
    """Specifies whether the lifecycle action should apply to snapshots associated with distributed AMIs."""

    containers: Optional[bool] = UNSET
    """Specifies whether the lifecycle action should apply to distributed containers."""


class LifecyclePolicyDetailActionIncludeResourcesDict(TypedDict):
    amis: NotRequired[bool]
    snapshots: NotRequired[bool]
    containers: NotRequired[bool]

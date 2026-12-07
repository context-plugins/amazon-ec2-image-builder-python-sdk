from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FastLaunchSnapshotConfiguration(SdkBaseModel):
    target_resource_count: Optional[int] = Field(default=UNSET, alias="targetResourceCount")
    """The number of pre-provisioned snapshots to keep on hand for a fast-launch enabled Windows AMI."""


class FastLaunchSnapshotConfigurationDict(TypedDict):
    target_resource_count: NotRequired[int]

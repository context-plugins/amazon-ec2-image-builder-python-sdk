from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lifecycle_execution_resource_state import LifecycleExecutionResourceState, LifecycleExecutionResourceStateDict


class LifecycleExecutionSnapshotResource(SdkBaseModel):
    snapshot_id: Optional[str] = Field(default=UNSET, alias="snapshotId")
    """Identifies the impacted snapshot resource."""

    state: Optional[LifecycleExecutionResourceState] = UNSET


class LifecycleExecutionSnapshotResourceDict(TypedDict):
    snapshot_id: NotRequired[str]
    state: NotRequired[LifecycleExecutionResourceStateDict]

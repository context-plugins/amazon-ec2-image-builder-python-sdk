from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .lifecycle_execution_resource_action import LifecycleExecutionResourceAction, LifecycleExecutionResourceActionDict
from .lifecycle_execution_resource_state import LifecycleExecutionResourceState, LifecycleExecutionResourceStateDict
from .lifecycle_execution_snapshot_resource import (
    LifecycleExecutionSnapshotResource,
    LifecycleExecutionSnapshotResourceDict,
)


class LifecycleExecutionResource(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The account that owns the impacted resource."""

    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    """Identifies the impacted resource. The resource ID depends on the type of resource, as follows. Image Builder
    image resources: Amazon Resource Name (ARN) Distributed AMIs: AMI ID Container images distributed to an ECR
    repository: image URI or SHA Digest"""

    state: Optional[LifecycleExecutionResourceState] = UNSET
    action: Optional[LifecycleExecutionResourceAction] = UNSET
    region: Optional[str] = UNSET
    """The Amazon Web Services Region where the lifecycle execution resource is stored."""

    snapshots: Optional[list[LifecycleExecutionSnapshotResource]] = UNSET
    """A list of associated resource snapshots for the impacted resource if it’s an AMI."""

    image_uris: Optional[list[str]] = Field(default=UNSET, alias="imageUris")
    """For an impacted container image, this identifies a list of URIs for associated container images distributed to
    ECR repositories."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The starting timestamp from the lifecycle action that was applied to the resource."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The ending timestamp from the lifecycle action that was applied to the resource."""


class LifecycleExecutionResourceDict(TypedDict):
    account_id: NotRequired[str]
    resource_id: NotRequired[str]
    state: NotRequired[LifecycleExecutionResourceStateDict]
    action: NotRequired[LifecycleExecutionResourceActionDict]
    region: NotRequired[str]
    snapshots: NotRequired[list[LifecycleExecutionSnapshotResourceDict]]
    image_uris: NotRequired[list[str]]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]

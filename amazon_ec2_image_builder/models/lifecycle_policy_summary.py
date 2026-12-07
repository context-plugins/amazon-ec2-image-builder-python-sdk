from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.resource_type import ResourceTypeOrStr
from .enums.status_lifecycle_policy_summary import StatusLifecyclePolicySummaryOrStr


class LifecyclePolicySummary(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the lifecycle policy."""

    name: Optional[str] = UNSET
    """The name of the lifecycle policy."""

    description: Optional[str] = UNSET
    """Optional description for the lifecycle policy."""

    status: Optional[StatusLifecyclePolicySummaryOrStr] = UNSET
    """The lifecycle policy resource status."""

    execution_role: Optional[str] = Field(default=UNSET, alias="executionRole")
    """The name or Amazon Resource Name (ARN) of the IAM role that Image Builder uses to run the lifecycle policy."""

    resource_type: Optional[ResourceTypeOrStr] = Field(default=UNSET, alias="resourceType")
    """The type of resources the lifecycle policy targets."""

    date_created: Optional[RFC3339DateTime] = Field(default=UNSET, alias="dateCreated")
    """The timestamp when Image Builder created the lifecycle policy resource."""

    date_updated: Optional[RFC3339DateTime] = Field(default=UNSET, alias="dateUpdated")
    """The timestamp when Image Builder updated the lifecycle policy resource."""

    date_last_run: Optional[RFC3339DateTime] = Field(default=UNSET, alias="dateLastRun")
    """The timestamp for the last time Image Builder ran the lifecycle policy."""

    tags: Optional[dict[str, str]] = UNSET
    """To help manage your lifecycle policy resources, you can assign your own metadata to each resource in the form of
    tags. Each tag consists of a key and an optional value, both of which you define."""


class LifecyclePolicySummaryDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[StatusLifecyclePolicySummaryOrStr]
    execution_role: NotRequired[str]
    resource_type: NotRequired[ResourceTypeOrStr]
    date_created: NotRequired[RFC3339DateTime]
    date_updated: NotRequired[RFC3339DateTime]
    date_last_run: NotRequired[RFC3339DateTime]
    tags: NotRequired[dict[str, str]]

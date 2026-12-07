from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.resource_type import ResourceTypeOrStr
from .enums.status_lifecycle_policy import StatusLifecyclePolicyOrStr
from .lifecycle_policy_detail import LifecyclePolicyDetail, LifecyclePolicyDetailDict
from .lifecycle_policy_resource_selection import LifecyclePolicyResourceSelection, LifecyclePolicyResourceSelectionDict


class LifecyclePolicy(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the lifecycle policy resource."""

    name: Optional[str] = UNSET
    """The name of the lifecycle policy."""

    description: Optional[str] = UNSET
    """Optional description for the lifecycle policy."""

    status: Optional[StatusLifecyclePolicyOrStr] = UNSET
    """Indicates whether the lifecycle policy resource is enabled. Only enabled policies run on their schedule.
    Disabling or deleting a policy removes its schedule and cancels any in-flight lifecycle execution."""

    execution_role: Optional[str] = Field(default=UNSET, alias="executionRole")
    """The name or Amazon Resource Name (ARN) of the IAM role that Image Builder uses to run the lifecycle policy. This
    is a custom role that you create."""

    resource_type: Optional[ResourceTypeOrStr] = Field(default=UNSET, alias="resourceType")
    """The type of resources the lifecycle policy targets."""

    policy_details: Optional[list[LifecyclePolicyDetail]] = Field(default=UNSET, alias="policyDetails")
    """The list of rules for the lifecycle policy. Each rule pairs an action with a filter and optional exclusion rules.
    A policy can contain at most one rule per action type."""

    resource_selection: Optional[LifecyclePolicyResourceSelection] = Field(default=UNSET, alias="resourceSelection")
    date_created: Optional[RFC3339DateTime] = Field(default=UNSET, alias="dateCreated")
    """The timestamp when Image Builder created the lifecycle policy resource."""

    date_updated: Optional[RFC3339DateTime] = Field(default=UNSET, alias="dateUpdated")
    """The timestamp when Image Builder updated the lifecycle policy resource."""

    date_last_run: Optional[RFC3339DateTime] = Field(default=UNSET, alias="dateLastRun")
    """The timestamp for the last time Image Builder ran the lifecycle policy."""

    tags: Optional[dict[str, str]] = UNSET
    """To help manage your lifecycle policy resources, you can assign your own metadata to each resource in the form of
    tags. Each tag consists of a key and an optional value, both of which you define."""


class LifecyclePolicyDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[StatusLifecyclePolicyOrStr]
    execution_role: NotRequired[str]
    resource_type: NotRequired[ResourceTypeOrStr]
    policy_details: NotRequired[list[LifecyclePolicyDetailDict]]
    resource_selection: NotRequired[LifecyclePolicyResourceSelectionDict]
    date_created: NotRequired[RFC3339DateTime]
    date_updated: NotRequired[RFC3339DateTime]
    date_last_run: NotRequired[RFC3339DateTime]
    tags: NotRequired[dict[str, str]]

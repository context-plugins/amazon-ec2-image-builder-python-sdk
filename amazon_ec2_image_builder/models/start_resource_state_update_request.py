from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .resource_state import ResourceState, ResourceStateDict
from .resource_state_update_exclusion_rules import (
    ResourceStateUpdateExclusionRules,
    ResourceStateUpdateExclusionRulesDict,
)
from .resource_state_update_include_resources import (
    ResourceStateUpdateIncludeResources,
    ResourceStateUpdateIncludeResourcesDict,
)


class StartResourceStateUpdateRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) of the image build version to update. The image must be in one of these terminal
    states: AVAILABLE, DEPRECATED, DISABLED, FAILED, or CANCELLED. Images with FAILED or CANCELLED status can transition
    only to DELETED."""

    state: ResourceState
    execution_role: Optional[str] = Field(default=UNSET, alias="executionRole")
    """The name or Amazon Resource Name (ARN) of the IAM role that's used to update image state. You must provide this
    property together with includeResources. Neither is valid without the other."""

    include_resources: Optional[ResourceStateUpdateIncludeResources] = Field(default=UNSET, alias="includeResources")
    exclusion_rules: Optional[ResourceStateUpdateExclusionRules] = Field(default=UNSET, alias="exclusionRules")
    update_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updateAt")
    """The timestamp that indicates when resources are updated by a lifecycle action. This property is valid only when
    the target status is DEPRECATED, and the value must be a future time. If you don't specify a value, Image Builder
    begins the state update right away. For a scheduled deprecation, included AMIs get their EC2 deprecation time set
    immediately, and Image Builder schedules the image resource to transition to DEPRECATED at that time."""

    client_token: str = Field(alias="clientToken")
    """A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you
    retry a request with the same client token, Image Builder returns the original response without running the
    operation again. For more information, see Ensuring idempotency in the Amazon EC2 API Reference."""


class StartResourceStateUpdateRequestDict(TypedDict):
    resource_arn: str
    state: ResourceStateDict
    execution_role: NotRequired[str]
    include_resources: NotRequired[ResourceStateUpdateIncludeResourcesDict]
    exclusion_rules: NotRequired[ResourceStateUpdateExclusionRulesDict]
    update_at: NotRequired[RFC3339DateTime]
    client_token: str

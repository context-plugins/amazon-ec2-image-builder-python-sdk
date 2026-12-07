from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_update_lifecycle_policy_request import ResourceTypeUpdateLifecyclePolicyRequestOrStr
from .enums.status_update_lifecycle_policy_request import StatusUpdateLifecyclePolicyRequestOrStr
from .lifecycle_policy_detail import LifecyclePolicyDetail, LifecyclePolicyDetailDict
from .lifecycle_policy_resource_selection import LifecyclePolicyResourceSelection, LifecyclePolicyResourceSelectionDict


class UpdateLifecyclePolicyRequest(SdkBaseModel):
    lifecycle_policy_arn: str = Field(alias="lifecyclePolicyArn")
    """The Amazon Resource Name (ARN) of the lifecycle policy resource."""

    description: Optional[str] = UNSET
    """Optional description for the lifecycle policy. Because the update replaces the entire configuration, omitting
    this property removes any existing description."""

    status: Optional[StatusUpdateLifecyclePolicyRequestOrStr] = UNSET
    """Indicates whether the lifecycle policy resource is enabled. Defaults to ENABLED when omitted, so updating a
    disabled policy without setting this property re-enables it."""

    execution_role: str = Field(alias="executionRole")
    """The name or Amazon Resource Name (ARN) for the IAM role you create that grants Image Builder access to run
    lifecycle actions."""

    resource_type: ResourceTypeUpdateLifecyclePolicyRequestOrStr = Field(alias="resourceType")
    """The type of image resource that the lifecycle policy applies to. The value must match the policy's existing
    resource type. You can't change the resource type of an existing lifecycle policy."""

    policy_details: list[LifecyclePolicyDetail] = Field(alias="policyDetails")
    """The configuration details for a lifecycle policy resource."""

    resource_selection: LifecyclePolicyResourceSelection = Field(alias="resourceSelection")
    client_token: str = Field(alias="clientToken")
    """A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you
    retry a request with the same client token, Image Builder returns the original response without running the
    operation again. For more information, see Ensuring idempotency in the Amazon EC2 API Reference."""


class UpdateLifecyclePolicyRequestDict(TypedDict):
    lifecycle_policy_arn: str
    description: NotRequired[str]
    status: NotRequired[StatusUpdateLifecyclePolicyRequestOrStr]
    execution_role: str
    resource_type: ResourceTypeUpdateLifecyclePolicyRequestOrStr
    policy_details: list[LifecyclePolicyDetailDict]
    resource_selection: LifecyclePolicyResourceSelectionDict
    client_token: str

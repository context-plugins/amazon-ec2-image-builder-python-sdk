from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_create_lifecycle_policy_request import ResourceTypeCreateLifecyclePolicyRequestOrStr
from .enums.status_create_lifecycle_policy_request import StatusCreateLifecyclePolicyRequestOrStr
from .lifecycle_policy_detail import LifecyclePolicyDetail, LifecyclePolicyDetailDict
from .lifecycle_policy_resource_selection import LifecyclePolicyResourceSelection, LifecyclePolicyResourceSelectionDict


class CreateLifecyclePolicyRequest(SdkBaseModel):
    name: str
    """The name of the lifecycle policy to create. Policy names must be unique to your account in each Amazon Web
    Services Region. Image Builder generates the policy ARN from a normalized form of the name, so names that differ
    only in case, spaces, or underscores count as the same name. You can't change the name after creation."""

    description: Optional[str] = UNSET
    """Optional description for the lifecycle policy."""

    status: Optional[StatusCreateLifecyclePolicyRequestOrStr] = UNSET
    """Indicates whether the lifecycle policy resource is enabled. If you don't specify a status, it defaults to
    ENABLED. Only enabled policies run on their schedule."""

    execution_role: str = Field(alias="executionRole")
    """The name or Amazon Resource Name (ARN) for the IAM role you create that grants Image Builder access to run
    lifecycle actions. You must have permission to pass the role, and the role's trust policy must allow the Image
    Builder service principal to assume it."""

    resource_type: ResourceTypeCreateLifecyclePolicyRequestOrStr = Field(alias="resourceType")
    """The type of Image Builder resource that the lifecycle policy applies to. The resource type determines the allowed
    rule actions: policies for AMI-based Image Builder images support DELETE, DEPRECATE, and DISABLE, and policies for
    container-based Image Builder images support only DELETE. You can't change the resource type after creation."""

    policy_details: list[LifecyclePolicyDetail] = Field(alias="policyDetails")
    """Configuration details for the lifecycle policy rules. A policy can contain at most one rule per action type: one
    DELETE, one DEPRECATE, and one DISABLE."""

    resource_selection: LifecyclePolicyResourceSelection = Field(alias="resourceSelection")
    tags: Optional[dict[str, str]] = UNSET
    """Tags to apply to the lifecycle policy resource."""

    client_token: str = Field(alias="clientToken")
    """A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you
    retry a request with the same client token, Image Builder returns the original response without running the
    operation again. For more information, see Ensuring idempotency in the Amazon EC2 API Reference."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="dryRun")
    """Validates the required permissions and request parameters without performing the operation. If validation
    succeeds, the operation returns a DryRunOperationException error response."""


class CreateLifecyclePolicyRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    status: NotRequired[StatusCreateLifecyclePolicyRequestOrStr]
    execution_role: str
    resource_type: ResourceTypeCreateLifecyclePolicyRequestOrStr
    policy_details: list[LifecyclePolicyDetailDict]
    resource_selection: LifecyclePolicyResourceSelectionDict
    tags: NotRequired[dict[str, str]]
    client_token: str
    dry_run: NotRequired[bool]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeUpdateLifecyclePolicyRequest(str, Enum):
    """The type of image resource that the lifecycle policy applies to. The value must match the policy's existing
    resource type. You can't change the resource type of an existing lifecycle policy."""

    AMI_IMAGE = "AMI_IMAGE"
    CONTAINER_IMAGE = "CONTAINER_IMAGE"

    __str__ = str.__str__


ResourceTypeUpdateLifecyclePolicyRequestOrStr: TypeAlias = Annotated[
    ResourceTypeUpdateLifecyclePolicyRequest | str, open_enum_validator(ResourceTypeUpdateLifecyclePolicyRequest)
]

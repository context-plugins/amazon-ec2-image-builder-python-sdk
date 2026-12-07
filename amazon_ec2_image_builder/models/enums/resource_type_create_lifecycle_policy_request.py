from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeCreateLifecyclePolicyRequest(str, Enum):
    """The type of Image Builder resource that the lifecycle policy applies to. The resource type determines the allowed
    rule actions: policies for AMI-based Image Builder images support DELETE, DEPRECATE, and DISABLE, and policies for
    container-based Image Builder images support only DELETE. You can't change the resource type after creation."""

    AMI_IMAGE = "AMI_IMAGE"
    CONTAINER_IMAGE = "CONTAINER_IMAGE"

    __str__ = str.__str__


ResourceTypeCreateLifecyclePolicyRequestOrStr: TypeAlias = Annotated[
    ResourceTypeCreateLifecyclePolicyRequest | str, open_enum_validator(ResourceTypeCreateLifecyclePolicyRequest)
]

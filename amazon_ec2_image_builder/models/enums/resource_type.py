from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceType(str, Enum):
    """The type of resources the lifecycle policy targets."""

    AMI_IMAGE = "AMI_IMAGE"
    CONTAINER_IMAGE = "CONTAINER_IMAGE"

    __str__ = str.__str__


ResourceTypeOrStr: TypeAlias = Annotated[ResourceType | str, open_enum_validator(ResourceType)]

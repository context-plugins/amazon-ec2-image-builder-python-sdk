from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContainerTypeEc2ImageBuilderListcontainerrecipesApi(str, Enum):
    """Specifies the type of container, such as "Docker"."""

    DOCKER = "DOCKER"

    __str__ = str.__str__


ContainerTypeEc2ImageBuilderListcontainerrecipesApiOrStr: TypeAlias = Annotated[
    ContainerTypeEc2ImageBuilderListcontainerrecipesApi | str,
    open_enum_validator(ContainerTypeEc2ImageBuilderListcontainerrecipesApi),
]

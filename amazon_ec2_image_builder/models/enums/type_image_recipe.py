from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeImageRecipe(str, Enum):
    """The output image type. For an image recipe, this is always AMI. Container images are built from container
    recipes, a separate resource. This field isn't currently returned in responses."""

    AMI = "AMI"
    DOCKER = "DOCKER"

    __str__ = str.__str__


TypeImageRecipeOrStr: TypeAlias = Annotated[TypeImageRecipe | str, open_enum_validator(TypeImageRecipe)]

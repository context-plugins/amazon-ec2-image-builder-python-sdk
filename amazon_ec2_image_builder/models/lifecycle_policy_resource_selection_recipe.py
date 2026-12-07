from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LifecyclePolicyResourceSelectionRecipe(SdkBaseModel):
    name: str
    """The name of an Image Builder recipe that the lifecycle policy uses for resource selection."""

    semantic_version: str = Field(alias="semanticVersion")
    """The version of the Image Builder recipe specified by the name field."""


class LifecyclePolicyResourceSelectionRecipeDict(TypedDict):
    name: str
    semantic_version: str

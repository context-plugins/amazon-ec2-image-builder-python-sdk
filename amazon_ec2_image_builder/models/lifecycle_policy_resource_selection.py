from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lifecycle_policy_resource_selection_recipe import (
    LifecyclePolicyResourceSelectionRecipe,
    LifecyclePolicyResourceSelectionRecipeDict,
)


class LifecyclePolicyResourceSelection(SdkBaseModel):
    recipes: Optional[list[LifecyclePolicyResourceSelectionRecipe]] = UNSET
    """A list of recipes that are used as selection criteria for the output images that the lifecycle policy applies
    to."""

    tag_map: Optional[dict[str, str]] = Field(default=UNSET, alias="tagMap")
    """A list of tags that are used as selection criteria for the Image Builder image resources that the lifecycle
    policy applies to."""


class LifecyclePolicyResourceSelectionDict(TypedDict):
    recipes: NotRequired[list[LifecyclePolicyResourceSelectionRecipeDict]]
    tag_map: NotRequired[dict[str, str]]

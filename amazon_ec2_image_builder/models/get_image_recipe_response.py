from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_recipe import ImageRecipe, ImageRecipeDict
from .latest_version_references import LatestVersionReferences, LatestVersionReferencesDict


class GetImageRecipeResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    image_recipe: Optional[ImageRecipe] = Field(default=UNSET, alias="imageRecipe")
    latest_version_references: Optional[LatestVersionReferences] = Field(default=UNSET, alias="latestVersionReferences")


class GetImageRecipeResponseDict(TypedDict):
    request_id: NotRequired[str]
    image_recipe: NotRequired[ImageRecipeDict]
    latest_version_references: NotRequired[LatestVersionReferencesDict]

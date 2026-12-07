from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_recipe import ContainerRecipe, ContainerRecipeDict
from .latest_version_references import LatestVersionReferences, LatestVersionReferencesDict


class GetContainerRecipeResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    container_recipe: Optional[ContainerRecipe] = Field(default=UNSET, alias="containerRecipe")
    latest_version_references: Optional[LatestVersionReferences] = Field(default=UNSET, alias="latestVersionReferences")


class GetContainerRecipeResponseDict(TypedDict):
    request_id: NotRequired[str]
    container_recipe: NotRequired[ContainerRecipeDict]
    latest_version_references: NotRequired[LatestVersionReferencesDict]

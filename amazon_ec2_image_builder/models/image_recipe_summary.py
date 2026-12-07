from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.platform_image_recipe import PlatformImageRecipeOrStr


class ImageRecipeSummary(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the image recipe."""

    name: Optional[str] = UNSET
    """The name of the image recipe."""

    platform: Optional[PlatformImageRecipeOrStr] = UNSET
    """The platform of the image recipe."""

    owner: Optional[str] = UNSET
    """The owner of the image recipe."""

    parent_image: Optional[str] = Field(default=UNSET, alias="parentImage")
    """The base image of the image recipe."""

    date_created: Optional[str] = Field(default=UNSET, alias="dateCreated")
    """The date on which this image recipe was created."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags of the image recipe."""


class ImageRecipeSummaryDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    platform: NotRequired[PlatformImageRecipeOrStr]
    owner: NotRequired[str]
    parent_image: NotRequired[str]
    date_created: NotRequired[str]
    tags: NotRequired[dict[str, str]]

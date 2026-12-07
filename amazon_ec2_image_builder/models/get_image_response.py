from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image import Image, ImageDict
from .latest_version_references import LatestVersionReferences, LatestVersionReferencesDict


class GetImageResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    image: Optional[Image] = UNSET
    latest_version_references: Optional[LatestVersionReferences] = Field(default=UNSET, alias="latestVersionReferences")


class GetImageResponseDict(TypedDict):
    request_id: NotRequired[str]
    image: NotRequired[ImageDict]
    latest_version_references: NotRequired[LatestVersionReferencesDict]

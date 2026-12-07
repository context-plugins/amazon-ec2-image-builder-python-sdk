from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .component import Component, ComponentDict
from .latest_version_references import LatestVersionReferences, LatestVersionReferencesDict


class GetComponentResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    component: Optional[Component] = UNSET
    latest_version_references: Optional[LatestVersionReferences] = Field(default=UNSET, alias="latestVersionReferences")


class GetComponentResponseDict(TypedDict):
    request_id: NotRequired[str]
    component: NotRequired[ComponentDict]
    latest_version_references: NotRequired[LatestVersionReferencesDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .latest_version_references import LatestVersionReferences, LatestVersionReferencesDict


class CreateComponentResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """The client token that uniquely identifies the request."""

    component_build_version_arn: Optional[str] = Field(default=UNSET, alias="componentBuildVersionArn")
    """The Amazon Resource Name (ARN) of the component that the request created."""

    latest_version_references: Optional[LatestVersionReferences] = Field(default=UNSET, alias="latestVersionReferences")


class CreateComponentResponseDict(TypedDict):
    request_id: NotRequired[str]
    client_token: NotRequired[str]
    component_build_version_arn: NotRequired[str]
    latest_version_references: NotRequired[LatestVersionReferencesDict]

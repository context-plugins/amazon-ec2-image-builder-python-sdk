from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .latest_version_references import LatestVersionReferences, LatestVersionReferencesDict


class CreateWorkflowResponse(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """The client token that uniquely identifies the request."""

    workflow_build_version_arn: Optional[str] = Field(default=UNSET, alias="workflowBuildVersionArn")
    """The Amazon Resource Name (ARN) of the workflow resource that the request created."""

    latest_version_references: Optional[LatestVersionReferences] = Field(default=UNSET, alias="latestVersionReferences")


class CreateWorkflowResponseDict(TypedDict):
    client_token: NotRequired[str]
    workflow_build_version_arn: NotRequired[str]
    latest_version_references: NotRequired[LatestVersionReferencesDict]

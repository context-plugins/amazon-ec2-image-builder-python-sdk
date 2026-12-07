from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .latest_version_references import LatestVersionReferences, LatestVersionReferencesDict
from .workflow import Workflow, WorkflowDict


class GetWorkflowResponse(SdkBaseModel):
    workflow: Optional[Workflow] = UNSET
    latest_version_references: Optional[LatestVersionReferences] = Field(default=UNSET, alias="latestVersionReferences")


class GetWorkflowResponseDict(TypedDict):
    workflow: NotRequired[WorkflowDict]
    latest_version_references: NotRequired[LatestVersionReferencesDict]

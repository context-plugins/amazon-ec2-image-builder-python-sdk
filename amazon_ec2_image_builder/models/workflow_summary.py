from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_build import TypeBuildOrStr
from .workflow_state import WorkflowState, WorkflowStateDict


class WorkflowSummary(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the workflow resource."""

    name: Optional[str] = UNSET
    """The name of the workflow."""

    version: Optional[str] = UNSET
    """The version of the workflow."""

    description: Optional[str] = UNSET
    """Describes the workflow."""

    change_description: Optional[str] = Field(default=UNSET, alias="changeDescription")
    """The change description for the current version of the workflow resource."""

    type_: Optional[TypeBuildOrStr] = Field(default=UNSET, alias="type")
    """The image creation stage that this workflow applies to."""

    owner: Optional[str] = UNSET
    """The owner of the workflow resource."""

    state: Optional[WorkflowState] = UNSET
    date_created: Optional[str] = Field(default=UNSET, alias="dateCreated")
    """The original creation date of the workflow resource."""

    tags: Optional[dict[str, str]] = UNSET
    """Contains a list of tags that are defined for the workflow."""


class WorkflowSummaryDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    version: NotRequired[str]
    description: NotRequired[str]
    change_description: NotRequired[str]
    type_: NotRequired[TypeBuildOrStr]
    owner: NotRequired[str]
    state: NotRequired[WorkflowStateDict]
    date_created: NotRequired[str]
    tags: NotRequired[dict[str, str]]

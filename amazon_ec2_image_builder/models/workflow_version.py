from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_build import TypeBuildOrStr


class WorkflowVersion(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the workflow resource."""

    name: Optional[str] = UNSET
    """The name of the workflow."""

    version: Optional[str] = UNSET
    """The semantic version of the workflow resource. The format includes three nodes: ..."""

    description: Optional[str] = UNSET
    """Describes the workflow."""

    type_: Optional[TypeBuildOrStr] = Field(default=UNSET, alias="type")
    """The image creation stage that this workflow applies to."""

    owner: Optional[str] = UNSET
    """The owner of the workflow resource."""

    date_created: Optional[str] = Field(default=UNSET, alias="dateCreated")
    """The timestamp when Image Builder created the workflow version."""


class WorkflowVersionDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    version: NotRequired[str]
    description: NotRequired[str]
    type_: NotRequired[TypeBuildOrStr]
    owner: NotRequired[str]
    date_created: NotRequired[str]

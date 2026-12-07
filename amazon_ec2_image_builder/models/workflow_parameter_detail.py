from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WorkflowParameterDetail(SdkBaseModel):
    name: str
    """The name of this input parameter."""

    type_: str = Field(alias="type")
    """The type of input this parameter provides. Supported values are string, integer, boolean, and stringList."""

    default_value: Optional[list[str]] = Field(default=UNSET, alias="defaultValue")
    """The default value of this parameter if no input is provided."""

    description: Optional[str] = UNSET
    """Describes this parameter."""


class WorkflowParameterDetailDict(TypedDict):
    name: str
    type_: str
    default_value: NotRequired[list[str]]
    description: NotRequired[str]

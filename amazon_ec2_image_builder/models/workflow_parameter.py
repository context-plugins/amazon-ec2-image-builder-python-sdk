from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WorkflowParameter(SdkBaseModel):
    name: str
    """The name of the workflow parameter to set."""

    value: list[str]
    """Sets the value for the named workflow parameter."""


class WorkflowParameterDict(TypedDict):
    name: str
    value: list[str]

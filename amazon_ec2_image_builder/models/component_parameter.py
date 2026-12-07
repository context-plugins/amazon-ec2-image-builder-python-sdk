from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ComponentParameter(SdkBaseModel):
    name: str
    """The name of the component parameter to set."""

    value: list[str]
    """Sets the value for the named component parameter."""


class ComponentParameterDict(TypedDict):
    name: str
    value: list[str]

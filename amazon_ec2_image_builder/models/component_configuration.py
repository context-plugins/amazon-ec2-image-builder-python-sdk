from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .component_parameter import ComponentParameter, ComponentParameterDict


class ComponentConfiguration(SdkBaseModel):
    component_arn: str = Field(alias="componentArn")
    """The Amazon Resource Name (ARN) of the component. You can specify a build version ARN, or a component version ARN
    whose version segments can use x wildcards, for example 1.x.x."""

    parameters: Optional[list[ComponentParameter]] = UNSET
    """A group of parameter settings that Image Builder uses to configure the component for a specific recipe. You must
    supply a value for every component parameter that has no default value, and you can only supply parameters that the
    component defines."""


class ComponentConfigurationDict(TypedDict):
    component_arn: str
    parameters: NotRequired[list[ComponentParameterDict]]

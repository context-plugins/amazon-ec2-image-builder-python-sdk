from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ComponentFailureContext(SdkBaseModel):
    component_arn: Optional[str] = Field(default=UNSET, alias="componentArn")
    """The Amazon Resource Name (ARN) of the component build version that failed."""

    phase_name: Optional[str] = Field(default=UNSET, alias="phaseName")
    """The name of the phase in the component document where the failure occurred, such as build, validate, or test."""

    step_name: Optional[str] = Field(default=UNSET, alias="stepName")
    """The name of the step in the component document that failed."""

    action: Optional[str] = UNSET
    """The action that the failed step runs, for example ExecuteBash."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The error message from the step that failed. Image Builder truncates messages that are longer than 1024
    characters. The component log in Amazon CloudWatch Logs contains the full output."""


class ComponentFailureContextDict(TypedDict):
    component_arn: NotRequired[str]
    phase_name: NotRequired[str]
    step_name: NotRequired[str]
    action: NotRequired[str]
    error_message: NotRequired[str]

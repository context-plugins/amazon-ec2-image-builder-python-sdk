from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FastLaunchLaunchTemplateSpecification(SdkBaseModel):
    launch_template_id: Optional[str] = Field(default=UNSET, alias="launchTemplateId")
    """The ID of the launch template to use for Windows fast launch for a Windows AMI."""

    launch_template_name: Optional[str] = Field(default=UNSET, alias="launchTemplateName")
    """The name of the launch template to use for Windows fast launch for a Windows AMI."""

    launch_template_version: Optional[str] = Field(default=UNSET, alias="launchTemplateVersion")
    """The version of the launch template to use for Windows fast launch for a Windows AMI."""


class FastLaunchLaunchTemplateSpecificationDict(TypedDict):
    launch_template_id: NotRequired[str]
    launch_template_name: NotRequired[str]
    launch_template_version: NotRequired[str]

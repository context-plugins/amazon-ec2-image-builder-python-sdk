from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SystemsManagerAgent(SdkBaseModel):
    uninstall_after_build: Optional[bool] = Field(default=UNSET, alias="uninstallAfterBuild")
    """Specifies whether the Systems Manager agent is removed from your final build image before Image Builder creates
    the new AMI. If true, the agent is removed. If false, the agent is kept, so that it's included in the AMI. If you
    don't set this property, Image Builder removes the agent only if Image Builder installed the agent during the build.
    An agent that was pre-installed on the base image is kept."""


class SystemsManagerAgentDict(TypedDict):
    uninstall_after_build: NotRequired[bool]

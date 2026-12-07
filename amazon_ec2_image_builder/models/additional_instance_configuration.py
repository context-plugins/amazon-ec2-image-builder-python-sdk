from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .systems_manager_agent import SystemsManagerAgent, SystemsManagerAgentDict


class AdditionalInstanceConfiguration(SdkBaseModel):
    systems_manager_agent: Optional[SystemsManagerAgent] = Field(default=UNSET, alias="systemsManagerAgent")
    user_data_override: Optional[str] = Field(default=UNSET, alias="userDataOverride")
    """Use this property to provide commands or a command script to run when you launch your build instance. The
    userDataOverride property replaces any commands that Image Builder might have added to ensure that Systems Manager
    is installed on your Linux build instance. If you override the user data, make sure that you add commands to install
    Systems Manager, if it is not pre-installed on your base image. The user data is always base 64 encoded. For
    example, the following commands are encoded as IyEvYmluL2Jhc2gKbWtkaXIgLXAgL3Zhci9iYi8KdG91Y2ggL3Zhcg==: #!/bin/bash
    mkdir -p /var/bb/ touch /var"""


class AdditionalInstanceConfigurationDict(TypedDict):
    systems_manager_agent: NotRequired[SystemsManagerAgentDict]
    user_data_override: NotRequired[str]

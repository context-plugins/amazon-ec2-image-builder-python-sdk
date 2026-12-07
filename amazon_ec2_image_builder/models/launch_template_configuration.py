from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LaunchTemplateConfiguration(SdkBaseModel):
    launch_template_id: str = Field(alias="launchTemplateId")
    """Identifies the Amazon EC2 launch template to use."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The account ID that this configuration applies to."""

    set_default_version: Optional[bool] = Field(default=UNSET, alias="setDefaultVersion")
    """Specifies whether to make the new launch template version that Image Builder creates the default version of the
    launch template. If you don't set a value, Image Builder treats it as true."""


class LaunchTemplateConfigurationDict(TypedDict):
    launch_template_id: str
    account_id: NotRequired[str]
    set_default_version: NotRequired[bool]

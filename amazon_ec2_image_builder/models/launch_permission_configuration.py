from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LaunchPermissionConfiguration(SdkBaseModel):
    user_ids: Optional[list[str]] = Field(default=UNSET, alias="userIds")
    """The Amazon Web Services account IDs to grant launch permission to. Each listed account can use the distributed
    AMI to launch instances."""

    user_groups: Optional[list[str]] = Field(default=UNSET, alias="userGroups")
    """The name of the group that you want to grant launch permission to. The only supported value is all, which makes
    the distributed AMI public."""

    organization_arns: Optional[list[str]] = Field(default=UNSET, alias="organizationArns")
    """The ARN for an Amazon Web Services Organization that you want to share your AMI with. For more information, see
    What is Organizations?."""

    organizational_unit_arns: Optional[list[str]] = Field(default=UNSET, alias="organizationalUnitArns")
    """The ARN for an Organizations organizational unit (OU) that you want to share your AMI with. For more information
    about key concepts for Organizations, see Organizations terminology and concepts."""


class LaunchPermissionConfigurationDict(TypedDict):
    user_ids: NotRequired[list[str]]
    user_groups: NotRequired[list[str]]
    organization_arns: NotRequired[list[str]]
    organizational_unit_arns: NotRequired[list[str]]

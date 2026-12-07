from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .launch_permission_configuration import LaunchPermissionConfiguration, LaunchPermissionConfigurationDict


class AmiDistributionConfiguration(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the output AMI. The name must include the {{ imagebuilder:buildDate }} dynamic tag so that each build
    produces a uniquely named AMI. If you don't specify a name, Image Builder names the output AMI with the image name
    followed by the build timestamp, for example my-image 2022-10-26T22-30-05.912619Z."""

    description: Optional[str] = UNSET
    """The description to apply to the distributed AMI. Image Builder sets this as the output AMI's description in each
    target Region and account. If you don't specify a description, the AMI in the build Region uses the image recipe's
    description, if the recipe has one. Copies distributed to other Regions and accounts don't receive a default
    description."""

    target_account_ids: Optional[list[str]] = Field(default=UNSET, alias="targetAccountIds")
    """The Amazon Web Services account IDs to distribute the AMI to in this Region. Each listed account receives its own
    copy of the output AMI. If you don't specify accounts, Image Builder distributes the AMI only to your own
    account."""

    ami_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="amiTags")
    """The tags to apply to AMIs distributed to this Region."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The Amazon Resource Name (ARN) that uniquely identifies the KMS key used to encrypt the distributed image. This
    can be either the Key ARN or the Alias ARN. For more information, see Key identifiers (KeyId) in the Key Management
    Service Developer Guide."""

    launch_permission: Optional[LaunchPermissionConfiguration] = Field(default=UNSET, alias="launchPermission")


class AmiDistributionConfigurationDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    target_account_ids: NotRequired[list[str]]
    ami_tags: NotRequired[dict[str, str]]
    kms_key_id: NotRequired[str]
    launch_permission: NotRequired[LaunchPermissionConfigurationDict]

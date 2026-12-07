from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_metadata_options import InstanceMetadataOptions, InstanceMetadataOptionsDict
from .logging import Logging, LoggingDict
from .parent_instance_configuration import ParentInstanceConfiguration, ParentInstanceConfigurationDict
from .placement import Placement, PlacementDict


class InfrastructureConfiguration(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the infrastructure configuration."""

    name: Optional[str] = UNSET
    """The name of the infrastructure configuration."""

    description: Optional[str] = UNSET
    """The description of the infrastructure configuration."""

    instance_types: Optional[list[str]] = Field(default=UNSET, alias="instanceTypes")
    """The instance types of the infrastructure configuration."""

    instance_profile_name: Optional[str] = Field(default=UNSET, alias="instanceProfileName")
    """The instance profile of the infrastructure configuration."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="securityGroupIds")
    """The security group IDs of the infrastructure configuration."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="subnetId")
    """The subnet ID of the infrastructure configuration."""

    logging: Optional[Logging] = UNSET
    key_pair: Optional[str] = Field(default=UNSET, alias="keyPair")
    """The Amazon EC2 key pair of the infrastructure configuration."""

    terminate_instance_on_failure: Optional[bool] = Field(default=UNSET, alias="terminateInstanceOnFailure")
    """Indicates whether Image Builder terminates the build and test instances when the image build fails. When false,
    Image Builder retains the instance so that you can debug it."""

    sns_topic_arn: Optional[str] = Field(default=UNSET, alias="snsTopicArn")
    """The Amazon Resource Name (ARN) of the SNS topic to which Image Builder sends image build event notifications.
    Specify a standard topic. Image Builder doesn't support FIFO topics. EC2 Image Builder can't send notifications to
    SNS topics that are encrypted using keys from other accounts. If your SNS topic is encrypted, the key must be owned
    by the same account that owns your Image Builder resources."""

    date_created: Optional[str] = Field(default=UNSET, alias="dateCreated")
    """The date on which the infrastructure configuration was created."""

    date_updated: Optional[str] = Field(default=UNSET, alias="dateUpdated")
    """The date on which the infrastructure configuration was last updated."""

    resource_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="resourceTags")
    """The metadata tags assigned to the Amazon EC2 build and test instances that Image Builder launches during image
    creation."""

    instance_metadata_options: Optional[InstanceMetadataOptions] = Field(default=UNSET, alias="instanceMetadataOptions")
    tags: Optional[dict[str, str]] = UNSET
    """The tags of the infrastructure configuration."""

    placement: Optional[Placement] = UNSET
    terminate_instance_on_completion: Optional[bool] = Field(default=UNSET, alias="terminateInstanceOnCompletion")
    """Specifies whether Image Builder terminates build and test instances when image creation ends without a
    failure."""

    parent_instance: Optional[ParentInstanceConfiguration] = Field(default=UNSET, alias="parentInstance")


class InfrastructureConfigurationDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    instance_types: NotRequired[list[str]]
    instance_profile_name: NotRequired[str]
    security_group_ids: NotRequired[list[str]]
    subnet_id: NotRequired[str]
    logging: NotRequired[LoggingDict]
    key_pair: NotRequired[str]
    terminate_instance_on_failure: NotRequired[bool]
    sns_topic_arn: NotRequired[str]
    date_created: NotRequired[str]
    date_updated: NotRequired[str]
    resource_tags: NotRequired[dict[str, str]]
    instance_metadata_options: NotRequired[InstanceMetadataOptionsDict]
    tags: NotRequired[dict[str, str]]
    placement: NotRequired[PlacementDict]
    terminate_instance_on_completion: NotRequired[bool]
    parent_instance: NotRequired[ParentInstanceConfigurationDict]

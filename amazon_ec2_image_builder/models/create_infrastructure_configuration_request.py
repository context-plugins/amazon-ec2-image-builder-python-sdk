from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_metadata_options import InstanceMetadataOptions, InstanceMetadataOptionsDict
from .logging import Logging, LoggingDict
from .parent_instance_configuration import ParentInstanceConfiguration, ParentInstanceConfigurationDict
from .placement import Placement, PlacementDict


class CreateInfrastructureConfigurationRequest(SdkBaseModel):
    name: str
    """The name of the infrastructure configuration. Infrastructure configuration names must be unique to your account
    in each Amazon Web Services Region. Image Builder generates the infrastructure configuration ARN from a normalized
    form of the name, so names that differ only in case, spaces, or underscores count as the same name."""

    description: Optional[str] = UNSET
    """The description of the infrastructure configuration."""

    instance_types: Optional[list[str]] = Field(default=UNSET, alias="instanceTypes")
    """The instance types of the infrastructure configuration. You can specify one or more instance types to use for
    this build. Image Builder picks one of these instance types based on availability. If you don't specify instance
    types, Image Builder selects compatible instance types automatically. If you specify a Dedicated Host, Image Builder
    uses only instance types that the host supports."""

    instance_profile_name: str = Field(alias="instanceProfileName")
    """The instance profile to associate with the instance used to customize your Amazon EC2 AMI. The instance profile
    must exist in your account."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="securityGroupIds")
    """The security group IDs to associate with the instance used to customize your Amazon EC2 AMI."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="subnetId")
    """The subnet ID in which to place the instance used to customize your Amazon EC2 AMI. If you specify subnetId, you
    must also specify one or more security group IDs in securityGroupIds. Otherwise, the request fails."""

    logging: Optional[Logging] = UNSET
    key_pair: Optional[str] = Field(default=UNSET, alias="keyPair")
    """The key pair of the infrastructure configuration. You can use this to log on to and debug the instance used to
    create your image."""

    terminate_instance_on_failure: Optional[bool] = Field(default=UNSET, alias="terminateInstanceOnFailure")
    """Specifies whether to terminate the instance on failure. Set to false if you want Image Builder to retain the
    instance used to configure your AMI if the build or test phase of your workflow fails. Defaults to true."""

    terminate_instance_on_completion: Optional[bool] = Field(default=UNSET, alias="terminateInstanceOnCompletion")
    """Specifies whether Image Builder terminates build and test instances when image creation ends without a failure
    (success, cancellation, or expiration). Defaults to true."""

    sns_topic_arn: Optional[str] = Field(default=UNSET, alias="snsTopicArn")
    """The Amazon Resource Name (ARN) of the SNS topic to which Image Builder sends image build event notifications.
    Specify a standard topic. Image Builder doesn't support FIFO topics. Image Builder validates the topic when you
    create or update the configuration. You must have permission to publish to the topic. EC2 Image Builder can't send
    notifications to SNS topics that are encrypted using keys from other accounts. If your SNS topic is encrypted, the
    key must be owned by the same account that owns your Image Builder resources."""

    resource_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="resourceTags")
    """The metadata tags to assign to the Amazon EC2 instance that Image Builder launches during the build process. Tags
    are formatted as key value pairs. Tag keys can't begin with aws: or match one of the following reserved keys:
    CreatedBy, Ec2ImageBuilderArn, Name, or Tags."""

    instance_metadata_options: Optional[InstanceMetadataOptions] = Field(default=UNSET, alias="instanceMetadataOptions")
    tags: Optional[dict[str, str]] = UNSET
    """The metadata tags to assign to the infrastructure configuration resource that Image Builder creates as output.
    Tags are formatted as key value pairs."""

    placement: Optional[Placement] = UNSET
    parent_instance: Optional[ParentInstanceConfiguration] = Field(default=UNSET, alias="parentInstance")
    client_token: str = Field(alias="clientToken")
    """A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you
    retry a request with the same client token, Image Builder returns the original response without running the
    operation again. For more information, see Ensuring idempotency in the Amazon EC2 API Reference."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="dryRun")
    """Validates the required permissions and request parameters without performing the operation. If validation
    succeeds, the operation returns a DryRunOperationException error response."""


class CreateInfrastructureConfigurationRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    instance_types: NotRequired[list[str]]
    instance_profile_name: str
    security_group_ids: NotRequired[list[str]]
    subnet_id: NotRequired[str]
    logging: NotRequired[LoggingDict]
    key_pair: NotRequired[str]
    terminate_instance_on_failure: NotRequired[bool]
    terminate_instance_on_completion: NotRequired[bool]
    sns_topic_arn: NotRequired[str]
    resource_tags: NotRequired[dict[str, str]]
    instance_metadata_options: NotRequired[InstanceMetadataOptionsDict]
    tags: NotRequired[dict[str, str]]
    placement: NotRequired[PlacementDict]
    parent_instance: NotRequired[ParentInstanceConfigurationDict]
    client_token: str
    dry_run: NotRequired[bool]

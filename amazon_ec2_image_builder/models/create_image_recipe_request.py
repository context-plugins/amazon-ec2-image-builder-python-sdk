from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .additional_instance_configuration import AdditionalInstanceConfiguration, AdditionalInstanceConfigurationDict
from .component_configuration import ComponentConfiguration, ComponentConfigurationDict
from .instance_block_device_mapping import InstanceBlockDeviceMapping, InstanceBlockDeviceMappingDict


class CreateImageRecipeRequest(SdkBaseModel):
    name: str
    """The name of the image recipe. The recipe name, combined with the semantic version, must be unique to your account
    in each Amazon Web Services Region. Image Builder generates the image recipe ARN from a normalized form of the name,
    so names that differ only in case, spaces, or underscores count as the same name."""

    description: Optional[str] = UNSET
    """The description of the image recipe."""

    semantic_version: str = Field(alias="semanticVersion")
    """The semantic version of the image recipe. This version follows the semantic version syntax. The semantic version
    has four nodes: ../. You can assign values for the first three, and can filter on all of them. Assignment: For the
    first three nodes, you can assign any positive integer value, including zero. The upper limit is 2^30-1, or
    1073741823, for each node. Image Builder automatically assigns the build number to the fourth node. Patterns: You
    can use any numeric pattern that adheres to the assignment requirements for the nodes that you can assign. For
    example, you might choose a software ve"""

    components: Optional[list[ComponentConfiguration]] = UNSET
    """The components included in the image recipe. Components are optional. A recipe with no components bakes the base
    image without additional customization. You can specify each component only one time in a recipe. Components with a
    status of DEPRECATED or DISABLED can't be added to new recipes."""

    parent_image: str = Field(alias="parentImage")
    """The base image for customizations specified in the image recipe. You can specify the parent image using one of
    the following options: AMI ID Image Builder image Amazon Resource Name (ARN) Amazon Web Services Systems Manager
    (SSM) Parameter Store Parameter, prefixed by ssm:, followed by the parameter name or ARN. Amazon Web Services
    Marketplace product ID If you enter an AMI ID or an SSM parameter that contains the AMI ID, you must have access to
    the AMI. The AMI must also be in the Region where you're creating the recipe."""

    block_device_mappings: Optional[list[InstanceBlockDeviceMapping]] = Field(
        default=UNSET, alias="blockDeviceMappings"
    )
    """The block device mappings that Image Builder applies to the build instance and the output AMI. For example, you
    can override the size of the base image's root volume or attach additional EBS volumes."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags of the image recipe."""

    working_directory: Optional[str] = Field(default=UNSET, alias="workingDirectory")
    """The working directory used during build and test workflows. If you don't specify a working directory, Image
    Builder uses /tmp for Linux and macOS build instances, and C:/ for Windows build instances."""

    additional_instance_configuration: Optional[AdditionalInstanceConfiguration] = Field(
        default=UNSET, alias="additionalInstanceConfiguration"
    )
    ami_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="amiTags")
    """Tags that are applied to the AMI that Image Builder creates during the Build phase prior to image
    distribution."""

    ami_watermarks: Optional[list[str]] = Field(default=UNSET, alias="amiWatermarks")
    """The AMI watermark names to attach to the output AMI from this recipe. AMI watermarks are lineage markers. They
    automatically propagate to derivative AMIs when the source AMI is copied or distributed across Regions or accounts.
    AMI watermarks are supported only for image recipes. AMIs with watermarks cannot be made public."""

    client_token: str = Field(alias="clientToken")
    """A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you
    retry a request with the same client token, Image Builder returns the original response without running the
    operation again. For more information, see Ensuring idempotency in the Amazon EC2 API Reference."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="dryRun")
    """Validates the required permissions and request parameters without performing the operation. If validation
    succeeds, the operation returns a DryRunOperationException error response."""


class CreateImageRecipeRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    semantic_version: str
    components: NotRequired[list[ComponentConfigurationDict]]
    parent_image: str
    block_device_mappings: NotRequired[list[InstanceBlockDeviceMappingDict]]
    tags: NotRequired[dict[str, str]]
    working_directory: NotRequired[str]
    additional_instance_configuration: NotRequired[AdditionalInstanceConfigurationDict]
    ami_tags: NotRequired[dict[str, str]]
    ami_watermarks: NotRequired[list[str]]
    client_token: str
    dry_run: NotRequired[bool]

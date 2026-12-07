from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .additional_instance_configuration import AdditionalInstanceConfiguration, AdditionalInstanceConfigurationDict
from .component_configuration import ComponentConfiguration, ComponentConfigurationDict
from .enums.platform_image_recipe import PlatformImageRecipeOrStr
from .enums.type_image_recipe import TypeImageRecipeOrStr
from .instance_block_device_mapping import InstanceBlockDeviceMapping, InstanceBlockDeviceMappingDict


class ImageRecipe(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the image recipe."""

    type_: Optional[TypeImageRecipeOrStr] = Field(default=UNSET, alias="type")
    """The output image type. For an image recipe, this is always AMI. Container images are built from container
    recipes, a separate resource. This field isn't currently returned in responses."""

    name: Optional[str] = UNSET
    """The name of the image recipe."""

    description: Optional[str] = UNSET
    """The description of the image recipe."""

    platform: Optional[PlatformImageRecipeOrStr] = UNSET
    """The platform of the image recipe."""

    owner: Optional[str] = UNSET
    """The owner of the image recipe."""

    version: Optional[str] = UNSET
    """The version of the image recipe."""

    components: Optional[list[ComponentConfiguration]] = UNSET
    """The components that are included in the image recipe. A recipe can contain a maximum of 20 build and test
    components in any combination, by default. This maximum is an adjustable quota. For more information, see EC2 Image
    Builder endpoints and quotas in the Amazon Web Services General Reference."""

    parent_image: Optional[str] = Field(default=UNSET, alias="parentImage")
    """The base image for customizations specified in the image recipe. You can specify the parent image using one of
    the following options: AMI ID Image Builder image Amazon Resource Name (ARN) Amazon Web Services Systems Manager
    (SSM) Parameter Store Parameter, prefixed by ssm:, followed by the parameter name or ARN. Amazon Web Services
    Marketplace product ID"""

    block_device_mappings: Optional[list[InstanceBlockDeviceMapping]] = Field(
        default=UNSET, alias="blockDeviceMappings"
    )
    """The block device mappings to apply when creating images from this recipe."""

    date_created: Optional[str] = Field(default=UNSET, alias="dateCreated")
    """The date on which this image recipe was created."""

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
    """The AMI watermark names attached to the output AMI from this recipe. AMI watermarks are lineage markers that
    automatically propagate to derivative AMIs when the source AMI is copied or distributed."""


class ImageRecipeDict(TypedDict):
    arn: NotRequired[str]
    type_: NotRequired[TypeImageRecipeOrStr]
    name: NotRequired[str]
    description: NotRequired[str]
    platform: NotRequired[PlatformImageRecipeOrStr]
    owner: NotRequired[str]
    version: NotRequired[str]
    components: NotRequired[list[ComponentConfigurationDict]]
    parent_image: NotRequired[str]
    block_device_mappings: NotRequired[list[InstanceBlockDeviceMappingDict]]
    date_created: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    working_directory: NotRequired[str]
    additional_instance_configuration: NotRequired[AdditionalInstanceConfigurationDict]
    ami_tags: NotRequired[dict[str, str]]
    ami_watermarks: NotRequired[list[str]]

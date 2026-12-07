from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .component_configuration import ComponentConfiguration, ComponentConfigurationDict
from .enums.container_type import ContainerTypeOrStr
from .enums.platform_ec2_image_builder_getcontainerrecipe_api import PlatformEc2ImageBuilderGetcontainerrecipeApiOrStr
from .instance_configuration import InstanceConfiguration, InstanceConfigurationDict
from .target_container_repository import TargetContainerRepository, TargetContainerRepositoryDict


class ContainerRecipe(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the container recipe. Semantic versioning is included in each object's Amazon
    Resource Name (ARN), at the level that applies to that object as follows: Versionless ARNs and Name ARNs do not
    include specific values in any of the nodes. The nodes are either left off entirely, or they are specified as
    wildcards, for example: x.x.x. Version ARNs have only the first three nodes: .. Build version ARNs have all four
    nodes, and point to a specific build for a specific version of an object."""

    container_type: Optional[ContainerTypeOrStr] = Field(default=UNSET, alias="containerType")
    """Specifies the type of container, such as Docker."""

    name: Optional[str] = UNSET
    """The name of the container recipe."""

    description: Optional[str] = UNSET
    """The description of the container recipe."""

    platform: Optional[PlatformEc2ImageBuilderGetcontainerrecipeApiOrStr] = UNSET
    """The system platform for the container. Container recipes support only the Linux and Windows platforms."""

    owner: Optional[str] = UNSET
    """The owner of the container recipe."""

    version: Optional[str] = UNSET
    """The semantic version of the container recipe. The semantic version has four nodes: ../. You can assign values for
    the first three, and can filter on all of them. Assignment: For the first three nodes, you can assign any positive
    integer value, including zero. The upper limit is 2^30-1, or 1073741823, for each node. Image Builder automatically
    assigns the build number to the fourth node. Patterns: You can use any numeric pattern that adheres to the
    assignment requirements for the nodes that you can assign. For example, you might choose a software version pattern,
    such as 1.0.0, or a date, such"""

    components: Optional[list[ComponentConfiguration]] = UNSET
    """Build and test components that are included in the container recipe. A recipe can contain a maximum of 20 build
    and test components in any combination, by default. This maximum is an adjustable quota. For more information, see
    EC2 Image Builder endpoints and quotas in the Amazon Web Services General Reference."""

    instance_configuration: Optional[InstanceConfiguration] = Field(default=UNSET, alias="instanceConfiguration")
    dockerfile_template_data: Optional[str] = Field(default=UNSET, alias="dockerfileTemplateData")
    """The Dockerfile template that Image Builder uses to build the container image. The template can include contextual
    variables that Image Builder replaces with build information at build time. For the contextual variables that the
    template can include, see Create a new version of a container recipe in the EC2 Image Builder User Guide."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The KMS key that Image Builder uses to encrypt the recipe's Dockerfile template data at rest. This can be either
    the Key ARN or the Alias ARN. For more information, see Key identifiers (KeyId) in the Key Management Service
    Developer Guide. If you don't specify a key, Image Builder encrypts the template data with a KMS key that Image
    Builder owns. This key isn't used to encrypt the output container image."""

    encrypted: Optional[bool] = UNSET
    """Specifies whether the recipe's Dockerfile template data is encrypted at rest. Image Builder encrypts all
    Dockerfile template data at rest, so this value is always true. This field is retained for backward compatibility,
    and doesn't describe encryption of the output container image."""

    parent_image: Optional[str] = Field(default=UNSET, alias="parentImage")
    """The base image for customizations specified in the container recipe. This can contain an Image Builder image
    resource ARN or a container image URI, for example amazonlinux:latest."""

    date_created: Optional[str] = Field(default=UNSET, alias="dateCreated")
    """The date when this container recipe was created."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags that are attached to the container recipe."""

    working_directory: Optional[str] = Field(default=UNSET, alias="workingDirectory")
    """The working directory for use during build and test workflows."""

    target_repository: Optional[TargetContainerRepository] = Field(default=UNSET, alias="targetRepository")


class ContainerRecipeDict(TypedDict):
    arn: NotRequired[str]
    container_type: NotRequired[ContainerTypeOrStr]
    name: NotRequired[str]
    description: NotRequired[str]
    platform: NotRequired[PlatformEc2ImageBuilderGetcontainerrecipeApiOrStr]
    owner: NotRequired[str]
    version: NotRequired[str]
    components: NotRequired[list[ComponentConfigurationDict]]
    instance_configuration: NotRequired[InstanceConfigurationDict]
    dockerfile_template_data: NotRequired[str]
    kms_key_id: NotRequired[str]
    encrypted: NotRequired[bool]
    parent_image: NotRequired[str]
    date_created: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    working_directory: NotRequired[str]
    target_repository: NotRequired[TargetContainerRepositoryDict]

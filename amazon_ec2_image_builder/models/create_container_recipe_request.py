from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .component_configuration import ComponentConfiguration, ComponentConfigurationDict
from .enums.platform_override import PlatformOverrideOrStr
from .instance_configuration import InstanceConfiguration, InstanceConfigurationDict
from .target_container_repository import TargetContainerRepository, TargetContainerRepositoryDict


class CreateContainerRecipeRequest(SdkBaseModel):
    container_type: Literal["DOCKER"] = Field(default="DOCKER", alias="containerType")
    """The type of container to create."""

    name: str
    """The name of the container recipe. The recipe name, combined with the semantic version, must be unique to your
    account in each Amazon Web Services Region. Image Builder generates the container recipe ARN from a normalized form
    of the name, so names that differ only in case, spaces, or underscores count as the same name."""

    description: Optional[str] = UNSET
    """The description of the container recipe."""

    semantic_version: str = Field(alias="semanticVersion")
    """The semantic version of the container recipe. This version follows the semantic version syntax. The semantic
    version has four nodes: ../. You can assign values for the first three, and can filter on all of them. Assignment:
    For the first three nodes, you can assign any positive integer value, including zero. The upper limit is 2^30-1, or
    1073741823, for each node. Image Builder automatically assigns the build number to the fourth node. Patterns: You
    can use any numeric pattern that adheres to the assignment requirements for the nodes that you can assign. For
    example, you might choose a softwar"""

    components: Optional[list[ComponentConfiguration]] = UNSET
    """The components included in the container recipe. You can specify each component only one time in a recipe."""

    instance_configuration: Optional[InstanceConfiguration] = Field(default=UNSET, alias="instanceConfiguration")
    dockerfile_template_data: Optional[str] = Field(default=UNSET, alias="dockerfileTemplateData")
    """The Dockerfile template used to build your image, as an inline data blob. You must specify exactly one of the
    dockerfileTemplateData or dockerfileTemplateUri properties. For the contextual variables that the template can
    include, see Create a new version of a container recipe in the EC2 Image Builder User Guide."""

    dockerfile_template_uri: Optional[str] = Field(default=UNSET, alias="dockerfileTemplateUri")
    """The Amazon S3 URI for the Dockerfile template that is used to build your container image. You must have
    permission to read the object. Image Builder reads the object once, when it creates the recipe, and stores its
    content in the recipe. Later changes to the S3 object don't affect the recipe. You must specify exactly one of the
    dockerfileTemplateData or dockerfileTemplateUri properties."""

    platform_override: Optional[PlatformOverrideOrStr] = Field(default=UNSET, alias="platformOverride")
    """Specifies the operating system platform when you use a custom base image. Container recipes support only the
    Linux and Windows platforms."""

    image_os_version_override: Optional[str] = Field(default=UNSET, alias="imageOsVersionOverride")
    """Specifies the operating system version for the base image. Use this property only when the base image is a
    container image from a registry. When the base image is an Image Builder image, the operating system version comes
    from the parent image."""

    parent_image: str = Field(alias="parentImage")
    """The base image for the container recipe. This can be an Image Builder image resource ARN or a container image URI
    from a registry, for example amazonlinux:latest."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags that are attached to the container recipe."""

    working_directory: Optional[str] = Field(default=UNSET, alias="workingDirectory")
    """The working directory for use during build and test workflows."""

    target_repository: TargetContainerRepository = Field(alias="targetRepository")
    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The Amazon Resource Name (ARN) that uniquely identifies which KMS key is used to encrypt the Dockerfile template.
    This can be either the Key ARN or the Alias ARN. For more information, see Key identifiers (KeyId) in the Key
    Management Service Developer Guide."""

    client_token: str = Field(alias="clientToken")
    """A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you
    retry a request with the same client token, Image Builder returns the original response without running the
    operation again. For more information, see Ensuring idempotency in the Amazon EC2 API Reference."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="dryRun")
    """Validates the required permissions and request parameters without performing the operation. If validation
    succeeds, the operation returns a DryRunOperationException error response."""


class CreateContainerRecipeRequestDict(TypedDict):
    container_type: Literal["DOCKER"]
    name: str
    description: NotRequired[str]
    semantic_version: str
    components: NotRequired[list[ComponentConfigurationDict]]
    instance_configuration: NotRequired[InstanceConfigurationDict]
    dockerfile_template_data: NotRequired[str]
    dockerfile_template_uri: NotRequired[str]
    platform_override: NotRequired[PlatformOverrideOrStr]
    image_os_version_override: NotRequired[str]
    parent_image: str
    tags: NotRequired[dict[str, str]]
    working_directory: NotRequired[str]
    target_repository: TargetContainerRepositoryDict
    kms_key_id: NotRequired[str]
    client_token: str
    dry_run: NotRequired[bool]

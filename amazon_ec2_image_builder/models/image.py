from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .container_recipe import ContainerRecipe, ContainerRecipeDict
from .distribution_configuration import DistributionConfiguration, DistributionConfigurationDict
from .enums.build_type import BuildTypeOrStr
from .enums.image_source import ImageSourceOrStr
from .enums.platform_image import PlatformImageOrStr
from .enums.type_ec2_image_builder_getimage_api import TypeEc2ImageBuilderGetimageApiOrStr
from .image_logging_configuration import ImageLoggingConfiguration, ImageLoggingConfigurationDict
from .image_recipe import ImageRecipe, ImageRecipeDict
from .image_scan_state import ImageScanState, ImageScanStateDict
from .image_scanning_configuration import ImageScanningConfiguration, ImageScanningConfigurationDict
from .image_state import ImageState, ImageStateDict
from .image_tests_configuration import ImageTestsConfiguration, ImageTestsConfigurationDict
from .infrastructure_configuration import InfrastructureConfiguration, InfrastructureConfigurationDict
from .output_resources import OutputResources, OutputResourcesDict
from .workflow_configuration import WorkflowConfiguration, WorkflowConfigurationDict


class Image(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the image. Semantic versioning is included in each object's Amazon Resource
    Name (ARN), at the level that applies to that object as follows: Versionless ARNs and Name ARNs do not include
    specific values in any of the nodes. The nodes are either left off entirely, or they are specified as wildcards, for
    example: x.x.x. Version ARNs have only the first three nodes: .. Build version ARNs have all four nodes, and point
    to a specific build for a specific version of an object."""

    type_: Optional[TypeEc2ImageBuilderGetimageApiOrStr] = Field(default=UNSET, alias="type")
    """Specifies whether this image produces an AMI or a container image."""

    name: Optional[str] = UNSET
    """The name of the image."""

    version: Optional[str] = UNSET
    """The semantic version of the image. The semantic version has four nodes: ../. You can assign values for the first
    three, and can filter on all of them. Assignment: For the first three nodes, you can assign any positive integer
    value, including zero. The upper limit is 2^30-1, or 1073741823, for each node. Image Builder automatically assigns
    the build number to the fourth node. Patterns: You can use any numeric pattern that adheres to the assignment
    requirements for the nodes that you can assign. For example, you might choose a software version pattern, such as
    1.0.0, or a date, such as 2021.01."""

    platform: Optional[PlatformImageOrStr] = UNSET
    """The image operating system platform, such as Linux or Windows."""

    enhanced_image_metadata_enabled: Optional[bool] = Field(default=UNSET, alias="enhancedImageMetadataEnabled")
    """Indicates whether Image Builder collects additional information about the image, such as the operating system
    (OS) version and package list."""

    os_version: Optional[str] = Field(default=UNSET, alias="osVersion")
    """The operating system version for instances that launch from this image. For example, Amazon Linux 2, Ubuntu 18,
    or Microsoft Windows Server 2019."""

    state: Optional[ImageState] = UNSET
    image_recipe: Optional[ImageRecipe] = Field(default=UNSET, alias="imageRecipe")
    container_recipe: Optional[ContainerRecipe] = Field(default=UNSET, alias="containerRecipe")
    source_pipeline_name: Optional[str] = Field(default=UNSET, alias="sourcePipelineName")
    """The name of the image pipeline that created this image. Image Builder doesn't return this field for new images.
    Use sourcePipelineArn instead."""

    source_pipeline_arn: Optional[str] = Field(default=UNSET, alias="sourcePipelineArn")
    """The Amazon Resource Name (ARN) of the image pipeline that created this image. This field is only present for
    images that a pipeline execution created."""

    infrastructure_configuration: Optional[InfrastructureConfiguration] = Field(
        default=UNSET, alias="infrastructureConfiguration"
    )
    distribution_configuration: Optional[DistributionConfiguration] = Field(
        default=UNSET, alias="distributionConfiguration"
    )
    image_tests_configuration: Optional[ImageTestsConfiguration] = Field(default=UNSET, alias="imageTestsConfiguration")
    date_created: Optional[str] = Field(default=UNSET, alias="dateCreated")
    """The date on which Image Builder created this image."""

    output_resources: Optional[OutputResources] = Field(default=UNSET, alias="outputResources")
    tags: Optional[dict[str, str]] = UNSET
    """The tags that apply to this image."""

    build_type: Optional[BuildTypeOrStr] = Field(default=UNSET, alias="buildType")
    """Indicates the type of build that created this image. The build can be initiated in the following ways:
    USER_INITIATED – A manual pipeline build request. SCHEDULED – A pipeline build initiated by a cron expression in the
    Image Builder pipeline, or from EventBridge. IMPORT – A VM import created the image to use as the base image for the
    recipe. IMPORT_ISO – An ISO disk import created the image."""

    image_source: Optional[ImageSourceOrStr] = Field(default=UNSET, alias="imageSource")
    """The origin of the base image that Image Builder used to build this image."""

    scan_state: Optional[ImageScanState] = Field(default=UNSET, alias="scanState")
    image_scanning_configuration: Optional[ImageScanningConfiguration] = Field(
        default=UNSET, alias="imageScanningConfiguration"
    )
    deprecation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="deprecationTime")
    """The time when deprecation occurs for an image resource. This can be a past or future date."""

    lifecycle_execution_id: Optional[str] = Field(default=UNSET, alias="lifecycleExecutionId")
    """Identifies the last runtime instance of the lifecycle policy to take action on the image."""

    execution_role: Optional[str] = Field(default=UNSET, alias="executionRole")
    """The name or Amazon Resource Name (ARN) for the IAM role you create that grants Image Builder access to perform
    workflow actions."""

    workflows: Optional[list[WorkflowConfiguration]] = UNSET
    """The build, test, and distribution workflow configurations that are associated with the image."""

    logging_configuration: Optional[ImageLoggingConfiguration] = Field(default=UNSET, alias="loggingConfiguration")


class ImageDict(TypedDict):
    arn: NotRequired[str]
    type_: NotRequired[TypeEc2ImageBuilderGetimageApiOrStr]
    name: NotRequired[str]
    version: NotRequired[str]
    platform: NotRequired[PlatformImageOrStr]
    enhanced_image_metadata_enabled: NotRequired[bool]
    os_version: NotRequired[str]
    state: NotRequired[ImageStateDict]
    image_recipe: NotRequired[ImageRecipeDict]
    container_recipe: NotRequired[ContainerRecipeDict]
    source_pipeline_name: NotRequired[str]
    source_pipeline_arn: NotRequired[str]
    infrastructure_configuration: NotRequired[InfrastructureConfigurationDict]
    distribution_configuration: NotRequired[DistributionConfigurationDict]
    image_tests_configuration: NotRequired[ImageTestsConfigurationDict]
    date_created: NotRequired[str]
    output_resources: NotRequired[OutputResourcesDict]
    tags: NotRequired[dict[str, str]]
    build_type: NotRequired[BuildTypeOrStr]
    image_source: NotRequired[ImageSourceOrStr]
    scan_state: NotRequired[ImageScanStateDict]
    image_scanning_configuration: NotRequired[ImageScanningConfigurationDict]
    deprecation_time: NotRequired[RFC3339DateTime]
    lifecycle_execution_id: NotRequired[str]
    execution_role: NotRequired[str]
    workflows: NotRequired[list[WorkflowConfigurationDict]]
    logging_configuration: NotRequired[ImageLoggingConfigurationDict]

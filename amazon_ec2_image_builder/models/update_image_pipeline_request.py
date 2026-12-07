from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_ec2_image_builder_updateimagepipeline_api import StatusEc2ImageBuilderUpdateimagepipelineApiOrStr
from .image_scanning_configuration import ImageScanningConfiguration, ImageScanningConfigurationDict
from .image_tests_configuration import ImageTestsConfiguration, ImageTestsConfigurationDict
from .pipeline_logging_configuration import PipelineLoggingConfiguration, PipelineLoggingConfigurationDict
from .schedule import Schedule, ScheduleDict
from .workflow_configuration import WorkflowConfiguration, WorkflowConfigurationDict


class UpdateImagePipelineRequest(SdkBaseModel):
    image_pipeline_arn: str = Field(alias="imagePipelineArn")
    """The Amazon Resource Name (ARN) of the image pipeline that you want to update."""

    description: Optional[str] = UNSET
    """The description of the image pipeline."""

    image_recipe_arn: Optional[str] = Field(default=UNSET, alias="imageRecipeArn")
    """The Amazon Resource Name (ARN) of the image recipe that configures images created by this image pipeline. You
    must specify either this property or containerRecipeArn, but not both."""

    container_recipe_arn: Optional[str] = Field(default=UNSET, alias="containerRecipeArn")
    """The Amazon Resource Name (ARN) of the container recipe that is used to configure images created by this container
    pipeline. You must specify either this property or imageRecipeArn, but not both."""

    infrastructure_configuration_arn: str = Field(alias="infrastructureConfigurationArn")
    """The Amazon Resource Name (ARN) of the infrastructure configuration that Image Builder uses to build images
    created by this image pipeline."""

    distribution_configuration_arn: Optional[str] = Field(default=UNSET, alias="distributionConfigurationArn")
    """The Amazon Resource Name (ARN) of the distribution configuration that Image Builder uses to configure and
    distribute images created by this image pipeline."""

    image_tests_configuration: Optional[ImageTestsConfiguration] = Field(default=UNSET, alias="imageTestsConfiguration")
    enhanced_image_metadata_enabled: Optional[bool] = Field(default=UNSET, alias="enhancedImageMetadataEnabled")
    """Specifies whether to collect additional information about the image being created, including the operating system
    (OS) version and package list. Defaults to true."""

    schedule: Optional[Schedule] = UNSET
    status: Optional[StatusEc2ImageBuilderUpdateimagepipelineApiOrStr] = UNSET
    """The status of the image pipeline. Defaults to ENABLED when omitted. To keep a pipeline disabled, include this
    property set to DISABLED in your update request."""

    client_token: str = Field(alias="clientToken")
    """A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you
    retry a request with the same client token, Image Builder returns the original response without running the
    operation again. For more information, see Ensuring idempotency in the Amazon EC2 API Reference."""

    image_scanning_configuration: Optional[ImageScanningConfiguration] = Field(
        default=UNSET, alias="imageScanningConfiguration"
    )
    workflows: Optional[list[WorkflowConfiguration]] = UNSET
    """The array of workflow configuration objects for builds that this pipeline starts. You must also specify
    executionRole when you provide workflows."""

    logging_configuration: Optional[PipelineLoggingConfiguration] = Field(default=UNSET, alias="loggingConfiguration")
    execution_role: Optional[str] = Field(default=UNSET, alias="executionRole")
    """The name or Amazon Resource Name (ARN) for the IAM role you create that grants Image Builder access to perform
    workflow actions. If you omit this property, the pipeline reverts to the Image Builder service-linked role."""

    image_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="imageTags")
    """The tags that Image Builder applies to the Image Builder image resource that this pipeline's scheduled executions
    create. These tags don't apply to the output AMI. To tag output AMIs, use amiTags in the pipeline's distribution
    configuration."""


class UpdateImagePipelineRequestDict(TypedDict):
    image_pipeline_arn: str
    description: NotRequired[str]
    image_recipe_arn: NotRequired[str]
    container_recipe_arn: NotRequired[str]
    infrastructure_configuration_arn: str
    distribution_configuration_arn: NotRequired[str]
    image_tests_configuration: NotRequired[ImageTestsConfigurationDict]
    enhanced_image_metadata_enabled: NotRequired[bool]
    schedule: NotRequired[ScheduleDict]
    status: NotRequired[StatusEc2ImageBuilderUpdateimagepipelineApiOrStr]
    client_token: str
    image_scanning_configuration: NotRequired[ImageScanningConfigurationDict]
    workflows: NotRequired[list[WorkflowConfigurationDict]]
    logging_configuration: NotRequired[PipelineLoggingConfigurationDict]
    execution_role: NotRequired[str]
    image_tags: NotRequired[dict[str, str]]

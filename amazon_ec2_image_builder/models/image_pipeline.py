from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.last_run_status import LastRunStatusOrStr
from .enums.platform_ec2_image_builder_getimagepipeline_api import PlatformEc2ImageBuilderGetimagepipelineApiOrStr
from .enums.status_ec2_image_builder_getimagepipeline_api import StatusEc2ImageBuilderGetimagepipelineApiOrStr
from .image_scanning_configuration import ImageScanningConfiguration, ImageScanningConfigurationDict
from .image_tests_configuration import ImageTestsConfiguration, ImageTestsConfigurationDict
from .pipeline_logging_configuration import PipelineLoggingConfiguration, PipelineLoggingConfigurationDict
from .schedule import Schedule, ScheduleDict
from .workflow_configuration import WorkflowConfiguration, WorkflowConfigurationDict


class ImagePipeline(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the image pipeline."""

    name: Optional[str] = UNSET
    """The name of the image pipeline."""

    description: Optional[str] = UNSET
    """The description of the image pipeline."""

    platform: Optional[PlatformEc2ImageBuilderGetimagepipelineApiOrStr] = UNSET
    """The platform of the image pipeline, inherited from the recipe that the pipeline uses."""

    enhanced_image_metadata_enabled: Optional[bool] = Field(default=UNSET, alias="enhancedImageMetadataEnabled")
    """Specifies whether to collect additional information about the image being created, including the operating system
    (OS) version and package list. Defaults to true."""

    image_recipe_arn: Optional[str] = Field(default=UNSET, alias="imageRecipeArn")
    """The Amazon Resource Name (ARN) of the image recipe associated with this image pipeline."""

    container_recipe_arn: Optional[str] = Field(default=UNSET, alias="containerRecipeArn")
    """The Amazon Resource Name (ARN) of the container recipe that is used for this pipeline."""

    infrastructure_configuration_arn: Optional[str] = Field(default=UNSET, alias="infrastructureConfigurationArn")
    """The Amazon Resource Name (ARN) of the infrastructure configuration associated with this image pipeline."""

    distribution_configuration_arn: Optional[str] = Field(default=UNSET, alias="distributionConfigurationArn")
    """The Amazon Resource Name (ARN) of the distribution configuration associated with this image pipeline."""

    image_tests_configuration: Optional[ImageTestsConfiguration] = Field(default=UNSET, alias="imageTestsConfiguration")
    schedule: Optional[Schedule] = UNSET
    status: Optional[StatusEc2ImageBuilderGetimagepipelineApiOrStr] = UNSET
    """The status of the image pipeline. A disabled pipeline doesn't run on its schedule, but you can still start builds
    manually. Image Builder can also disable a pipeline automatically when consecutive scheduled builds fail."""

    date_created: Optional[str] = Field(default=UNSET, alias="dateCreated")
    """The date on which this image pipeline was created."""

    date_updated: Optional[str] = Field(default=UNSET, alias="dateUpdated")
    """The date on which this image pipeline was last updated."""

    date_last_run: Optional[str] = Field(default=UNSET, alias="dateLastRun")
    """The date on which this image pipeline was last run."""

    last_run_status: Optional[LastRunStatusOrStr] = Field(default=UNSET, alias="lastRunStatus")
    """The status of the last image that this pipeline built, such as BUILDING, TESTING, FAILED, or AVAILABLE."""

    date_next_run: Optional[str] = Field(default=UNSET, alias="dateNextRun")
    """The next date when the pipeline is scheduled to run."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags of this image pipeline."""

    image_scanning_configuration: Optional[ImageScanningConfiguration] = Field(
        default=UNSET, alias="imageScanningConfiguration"
    )
    image_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="imageTags")
    """The tags that Image Builder applies to the Image Builder image resource that this pipeline's scheduled executions
    create. These tags don't apply to the output AMI. Builds that you start manually use the tags from the
    StartImagePipelineExecution request instead."""

    execution_role: Optional[str] = Field(default=UNSET, alias="executionRole")
    """The name or Amazon Resource Name (ARN) for the IAM role you create that grants Image Builder access to perform
    workflow actions."""

    workflows: Optional[list[WorkflowConfiguration]] = UNSET
    """Contains the workflows that run for the image pipeline."""

    logging_configuration: Optional[PipelineLoggingConfiguration] = Field(default=UNSET, alias="loggingConfiguration")
    consecutive_failures: Optional[int] = Field(default=UNSET, alias="consecutiveFailures")
    """Image Builder tracks the number of consecutive failures for scheduled pipeline executions and takes one of the
    following actions each time it runs on a schedule: If the pipeline execution is successful, the number of
    consecutive failures resets to zero. If the pipeline execution fails, Image Builder increments the number of
    consecutive failures. If the failure count reaches the limit defined in the AutoDisablePolicy, Image Builder
    disables the pipeline. The consecutive failure count is also reset to zero under the following conditions: The
    pipeline runs manually and succeeds. The pipeline conf"""


class ImagePipelineDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    platform: NotRequired[PlatformEc2ImageBuilderGetimagepipelineApiOrStr]
    enhanced_image_metadata_enabled: NotRequired[bool]
    image_recipe_arn: NotRequired[str]
    container_recipe_arn: NotRequired[str]
    infrastructure_configuration_arn: NotRequired[str]
    distribution_configuration_arn: NotRequired[str]
    image_tests_configuration: NotRequired[ImageTestsConfigurationDict]
    schedule: NotRequired[ScheduleDict]
    status: NotRequired[StatusEc2ImageBuilderGetimagepipelineApiOrStr]
    date_created: NotRequired[str]
    date_updated: NotRequired[str]
    date_last_run: NotRequired[str]
    last_run_status: NotRequired[LastRunStatusOrStr]
    date_next_run: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    image_scanning_configuration: NotRequired[ImageScanningConfigurationDict]
    image_tags: NotRequired[dict[str, str]]
    execution_role: NotRequired[str]
    workflows: NotRequired[list[WorkflowConfigurationDict]]
    logging_configuration: NotRequired[PipelineLoggingConfigurationDict]
    consecutive_failures: NotRequired[int]

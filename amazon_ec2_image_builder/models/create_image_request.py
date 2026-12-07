from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_logging_configuration import ImageLoggingConfiguration, ImageLoggingConfigurationDict
from .image_scanning_configuration import ImageScanningConfiguration, ImageScanningConfigurationDict
from .image_tests_configuration import ImageTestsConfiguration, ImageTestsConfigurationDict
from .workflow_configuration import WorkflowConfiguration, WorkflowConfigurationDict


class CreateImageRequest(SdkBaseModel):
    image_recipe_arn: Optional[str] = Field(default=UNSET, alias="imageRecipeArn")
    """The Amazon Resource Name (ARN) of the image recipe that defines how images are configured, tested, and assessed.
    You must specify either this property or containerRecipeArn, but not both."""

    container_recipe_arn: Optional[str] = Field(default=UNSET, alias="containerRecipeArn")
    """The Amazon Resource Name (ARN) of the container recipe that defines how images are configured and tested. You
    must specify either this property or imageRecipeArn, but not both."""

    distribution_configuration_arn: Optional[str] = Field(default=UNSET, alias="distributionConfigurationArn")
    """The Amazon Resource Name (ARN) of the distribution configuration that defines and configures the outputs of the
    image build. If you don't specify a distribution configuration, Image Builder creates the output image only in the
    account and Amazon Web Services Region where the build runs."""

    infrastructure_configuration_arn: str = Field(alias="infrastructureConfigurationArn")
    """The Amazon Resource Name (ARN) of the infrastructure configuration that defines the environment in which your
    image will be built and tested."""

    image_tests_configuration: Optional[ImageTestsConfiguration] = Field(default=UNSET, alias="imageTestsConfiguration")
    enhanced_image_metadata_enabled: Optional[bool] = Field(default=UNSET, alias="enhancedImageMetadataEnabled")
    """Specifies whether to collect additional information about the image being created, including the operating system
    (OS) version and package list. Defaults to true."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags of the image."""

    client_token: str = Field(alias="clientToken")
    """A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you
    retry a request with the same client token, Image Builder returns the original response without running the
    operation again. For more information, see Ensuring idempotency in the Amazon EC2 API Reference."""

    image_scanning_configuration: Optional[ImageScanningConfiguration] = Field(
        default=UNSET, alias="imageScanningConfiguration"
    )
    workflows: Optional[list[WorkflowConfiguration]] = UNSET
    """The array of workflow configuration objects for the build. If you specify workflows, they replace the default
    workflows that Image Builder otherwise runs for the build, and you must also provide an executionRole."""

    execution_role: Optional[str] = Field(default=UNSET, alias="executionRole")
    """The name or Amazon Resource Name (ARN) for the IAM role you create that grants Image Builder access to perform
    workflow actions. This property is required if you specify workflows. If you don't provide a role, Image Builder
    uses the Image Builder service-linked role in your account, and creates it if it doesn't exist."""

    logging_configuration: Optional[ImageLoggingConfiguration] = Field(default=UNSET, alias="loggingConfiguration")


class CreateImageRequestDict(TypedDict):
    image_recipe_arn: NotRequired[str]
    container_recipe_arn: NotRequired[str]
    distribution_configuration_arn: NotRequired[str]
    infrastructure_configuration_arn: str
    image_tests_configuration: NotRequired[ImageTestsConfigurationDict]
    enhanced_image_metadata_enabled: NotRequired[bool]
    tags: NotRequired[dict[str, str]]
    client_token: str
    image_scanning_configuration: NotRequired[ImageScanningConfigurationDict]
    workflows: NotRequired[list[WorkflowConfigurationDict]]
    execution_role: NotRequired[str]
    logging_configuration: NotRequired[ImageLoggingConfigurationDict]

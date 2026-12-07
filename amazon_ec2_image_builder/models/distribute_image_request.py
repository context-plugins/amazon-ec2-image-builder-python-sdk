from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_logging_configuration import ImageLoggingConfiguration, ImageLoggingConfigurationDict


class DistributeImageRequest(SdkBaseModel):
    source_image: str = Field(alias="sourceImage")
    """The source image to distribute. You can specify the source in any of the following formats: An AMI ID. An Amazon
    Web Services Systems Manager Parameter Store reference, prefixed by ssm:, followed by the parameter name or ARN. An
    Image Builder image Amazon Resource Name (ARN). An image version ARN resolves to the latest available build version.
    Whichever format you use, the source must resolve to an AMI in the current Amazon Web Services Region."""

    distribution_configuration_arn: str = Field(alias="distributionConfigurationArn")
    """The Amazon Resource Name (ARN) of the distribution configuration. The configuration defines target Regions,
    accounts, and AMI settings. The distribution configuration must be in the same Region as this operation."""

    execution_role: str = Field(alias="executionRole")
    """The name or Amazon Resource Name (ARN) of the IAM role that Image Builder assumes to distribute the image."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags to apply to the new Image Builder image resource that this operation creates. To tag the output AMIs,
    use amiTags in the distribution configuration."""

    client_token: str = Field(alias="clientToken")
    """A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you
    retry a request with the same client token, Image Builder returns the original response without running the
    operation again. For more information, see Ensuring idempotency in the Amazon EC2 API Reference."""

    logging_configuration: Optional[ImageLoggingConfiguration] = Field(default=UNSET, alias="loggingConfiguration")


class DistributeImageRequestDict(TypedDict):
    source_image: str
    distribution_configuration_arn: str
    execution_role: str
    tags: NotRequired[dict[str, str]]
    client_token: str
    logging_configuration: NotRequired[ImageLoggingConfigurationDict]

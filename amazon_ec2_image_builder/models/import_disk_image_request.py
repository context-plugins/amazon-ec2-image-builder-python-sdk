from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_logging_configuration import ImageLoggingConfiguration, ImageLoggingConfigurationDict
from .register_image_options import RegisterImageOptions, RegisterImageOptionsDict
from .windows_configuration import WindowsConfiguration, WindowsConfigurationDict


class ImportDiskImageRequest(SdkBaseModel):
    name: str
    """The name of the image resource that's created from the import. Image Builder generates the image ARN from a
    normalized form of the name, so names that differ only in case, spaces, or underscores count as the same name. If an
    image with the same name and semantic version already exists in your account in the same Amazon Web Services Region,
    the import creates a new build version for it."""

    semantic_version: str = Field(alias="semanticVersion")
    """The semantic version to attach to the image that's created during the import process. This version follows the
    semantic version syntax."""

    description: Optional[str] = UNSET
    """The description for your disk image import."""

    platform: str
    """The operating system platform for the imported image. Allowed values include the following: Windows."""

    os_version: str = Field(alias="osVersion")
    """The operating system version for the imported image. The only supported value is Microsoft Windows 11."""

    execution_role: Optional[str] = Field(default=UNSET, alias="executionRole")
    """The name or Amazon Resource Name (ARN) for the IAM role you create that grants Image Builder access to perform
    workflow actions to import an image from a Microsoft ISO file. If you don't provide a role, Image Builder uses the
    Image Builder service-linked role in your account, and creates it if it doesn't exist."""

    infrastructure_configuration_arn: str = Field(alias="infrastructureConfigurationArn")
    """The Amazon Resource Name (ARN) of the infrastructure configuration resource that's used for launching the EC2
    instance on which the ISO image is built."""

    uri: str
    """The uri of the ISO disk file that's stored in Amazon S3, in s3://bucket/key format. The key must end with the
    .iso, .ISO, or .Iso extension, and the bucket must be owned by the account that makes the request."""

    logging_configuration: Optional[ImageLoggingConfiguration] = Field(default=UNSET, alias="loggingConfiguration")
    tags: Optional[dict[str, str]] = UNSET
    """Tags that are attached to image resources created from the import."""

    register_image_options: Optional[RegisterImageOptions] = Field(default=UNSET, alias="registerImageOptions")
    windows_configuration: Optional[WindowsConfiguration] = Field(default=UNSET, alias="windowsConfiguration")
    client_token: str = Field(alias="clientToken")
    """A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you
    retry a request with the same client token, Image Builder returns the original response without running the
    operation again. For more information, see Ensuring idempotency in the Amazon EC2 API Reference."""


class ImportDiskImageRequestDict(TypedDict):
    name: str
    semantic_version: str
    description: NotRequired[str]
    platform: str
    os_version: str
    execution_role: NotRequired[str]
    infrastructure_configuration_arn: str
    uri: str
    logging_configuration: NotRequired[ImageLoggingConfigurationDict]
    tags: NotRequired[dict[str, str]]
    register_image_options: NotRequired[RegisterImageOptionsDict]
    windows_configuration: NotRequired[WindowsConfigurationDict]
    client_token: str

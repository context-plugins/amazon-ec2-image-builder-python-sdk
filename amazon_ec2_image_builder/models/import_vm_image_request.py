from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.platform_ec2_image_builder_importvmimage_api import PlatformEc2ImageBuilderImportvmimageApiOrStr
from .image_logging_configuration import ImageLoggingConfiguration, ImageLoggingConfigurationDict


class ImportVmImageRequest(SdkBaseModel):
    name: str
    """The name of the base image that is created by the import process. Image Builder generates the image ARN from a
    normalized form of the name, so names that differ only in case, spaces, or underscores count as the same name. If an
    image with the same name and semantic version already exists in your account in the same Amazon Web Services Region,
    the import creates a new build version for it."""

    semantic_version: str = Field(alias="semanticVersion")
    """The semantic version to attach to the base image that was created during the import process. This version follows
    the semantic version syntax. The semantic version has four nodes: ../. You can assign values for the first three,
    and can filter on all of them. Assignment: For the first three nodes, you can assign any positive integer value,
    including zero. The upper limit is 2^30-1, or 1073741823, for each node. Image Builder automatically assigns the
    build number to the fourth node. Patterns: You can use any numeric pattern that adheres to the assignment
    requirements for the nodes that you can"""

    description: Optional[str] = UNSET
    """The description for the base image that is created by the import process."""

    platform: PlatformEc2ImageBuilderImportvmimageApiOrStr
    """The operating system platform for the imported VM."""

    os_version: Optional[str] = Field(default=UNSET, alias="osVersion")
    """The operating system version for the imported VM."""

    vm_import_task_id: str = Field(alias="vmImportTaskId")
    """The importTaskId (API) or ImportTaskId (CLI) from the Amazon EC2 VM import process. The import task doesn't need
    to be complete when you call ImportVmImage - Image Builder monitors the task and finishes creating the image when
    the task completes."""

    logging_configuration: Optional[ImageLoggingConfiguration] = Field(default=UNSET, alias="loggingConfiguration")
    tags: Optional[dict[str, str]] = UNSET
    """Tags that are attached to the import resources."""

    client_token: str = Field(alias="clientToken")
    """A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you
    retry a request with the same client token, Image Builder returns the original response without running the
    operation again. For more information, see Ensuring idempotency in the Amazon EC2 API Reference."""


class ImportVmImageRequestDict(TypedDict):
    name: str
    semantic_version: str
    description: NotRequired[str]
    platform: PlatformEc2ImageBuilderImportvmimageApiOrStr
    os_version: NotRequired[str]
    vm_import_task_id: str
    logging_configuration: NotRequired[ImageLoggingConfigurationDict]
    tags: NotRequired[dict[str, str]]
    client_token: str

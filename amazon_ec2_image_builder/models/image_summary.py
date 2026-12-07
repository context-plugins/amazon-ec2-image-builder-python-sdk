from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.build_type import BuildTypeOrStr
from .enums.image_source import ImageSourceOrStr
from .enums.platform_image import PlatformImageOrStr
from .enums.type_ec2_image_builder_getimage_api import TypeEc2ImageBuilderGetimageApiOrStr
from .image_logging_configuration import ImageLoggingConfiguration, ImageLoggingConfigurationDict
from .image_state import ImageState, ImageStateDict
from .output_resources import OutputResources, OutputResourcesDict


class ImageSummary(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the image."""

    name: Optional[str] = UNSET
    """The name of the image."""

    type_: Optional[TypeEc2ImageBuilderGetimageApiOrStr] = Field(default=UNSET, alias="type")
    """Specifies whether this image produces an AMI or a container image."""

    version: Optional[str] = UNSET
    """The version of the image."""

    platform: Optional[PlatformImageOrStr] = UNSET
    """The image operating system platform, such as Linux or Windows."""

    os_version: Optional[str] = Field(default=UNSET, alias="osVersion")
    """The operating system version of the instances that launch from this image. For example, Amazon Linux 2, Ubuntu
    18, or Microsoft Windows Server 2019."""

    state: Optional[ImageState] = UNSET
    owner: Optional[str] = UNSET
    """The owner of the image."""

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

    deprecation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="deprecationTime")
    """The time when deprecation occurs for an image resource. This can be a past or future date."""

    lifecycle_execution_id: Optional[str] = Field(default=UNSET, alias="lifecycleExecutionId")
    """Identifies the last runtime instance of the lifecycle policy to take action on the image."""

    logging_configuration: Optional[ImageLoggingConfiguration] = Field(default=UNSET, alias="loggingConfiguration")


class ImageSummaryDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    type_: NotRequired[TypeEc2ImageBuilderGetimageApiOrStr]
    version: NotRequired[str]
    platform: NotRequired[PlatformImageOrStr]
    os_version: NotRequired[str]
    state: NotRequired[ImageStateDict]
    owner: NotRequired[str]
    date_created: NotRequired[str]
    output_resources: NotRequired[OutputResourcesDict]
    tags: NotRequired[dict[str, str]]
    build_type: NotRequired[BuildTypeOrStr]
    image_source: NotRequired[ImageSourceOrStr]
    deprecation_time: NotRequired[RFC3339DateTime]
    lifecycle_execution_id: NotRequired[str]
    logging_configuration: NotRequired[ImageLoggingConfigurationDict]

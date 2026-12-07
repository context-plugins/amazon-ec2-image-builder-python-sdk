from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.build_type import BuildTypeOrStr
from .enums.image_source import ImageSourceOrStr
from .enums.platform_ec2_image_builder_list_images_api import PlatformEc2ImageBuilderListImagesApiOrStr
from .enums.type_ec2_image_builder_getimage_api import TypeEc2ImageBuilderGetimageApiOrStr


class ImageVersion(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of a specific version of an Image Builder image. Semantic versioning is included
    in each object's Amazon Resource Name (ARN), at the level that applies to that object as follows: Versionless ARNs
    and Name ARNs do not include specific values in any of the nodes. The nodes are either left off entirely, or they
    are specified as wildcards, for example: x.x.x. Version ARNs have only the first three nodes: .. Build version ARNs
    have all four nodes, and point to a specific build for a specific version of an object."""

    name: Optional[str] = UNSET
    """The name of this specific version of an Image Builder image."""

    type_: Optional[TypeEc2ImageBuilderGetimageApiOrStr] = Field(default=UNSET, alias="type")
    """Specifies whether this image produces an AMI or a container image."""

    version: Optional[str] = UNSET
    """The semantic version of the image. This version follows the semantic version syntax. The semantic version has
    four nodes: ../. You can assign values for the first three, and can filter on all of them. Assignment: For the first
    three nodes, you can assign any positive integer value, including zero. The upper limit is 2^30-1, or 1073741823,
    for each node. Image Builder automatically assigns the build number to the fourth node. Patterns: You can use any
    numeric pattern that adheres to the assignment requirements for the nodes that you can assign. For example, you
    might choose a software version p"""

    platform: Optional[PlatformEc2ImageBuilderListImagesApiOrStr] = UNSET
    """The operating system platform of the image version, for example "Windows" or "Linux"."""

    os_version: Optional[str] = Field(default=UNSET, alias="osVersion")
    """The operating system version of the image. For example, Amazon Linux 2023 or Microsoft Windows Server 2022."""

    owner: Optional[str] = UNSET
    """The owner of the image version."""

    date_created: Optional[str] = Field(default=UNSET, alias="dateCreated")
    """The date on which this specific version of the Image Builder image was created."""

    build_type: Optional[BuildTypeOrStr] = Field(default=UNSET, alias="buildType")
    """Indicates the type of build that created this image. The build can be initiated in the following ways:
    USER_INITIATED – A manual pipeline build request. SCHEDULED – A pipeline build initiated by a cron expression in the
    Image Builder pipeline, or from EventBridge. IMPORT – A VM import created the image to use as the base image for the
    recipe. IMPORT_ISO – An ISO disk import created the image."""

    image_source: Optional[ImageSourceOrStr] = Field(default=UNSET, alias="imageSource")
    """The origin of the base image that Image Builder used to build this image."""


class ImageVersionDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    type_: NotRequired[TypeEc2ImageBuilderGetimageApiOrStr]
    version: NotRequired[str]
    platform: NotRequired[PlatformEc2ImageBuilderListImagesApiOrStr]
    os_version: NotRequired[str]
    owner: NotRequired[str]
    date_created: NotRequired[str]
    build_type: NotRequired[BuildTypeOrStr]
    image_source: NotRequired[ImageSourceOrStr]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.container_type_ec2_image_builder_listcontainerrecipes_api import (
    ContainerTypeEc2ImageBuilderListcontainerrecipesApiOrStr,
)
from .enums.platform_ec2_image_builder_getcontainerrecipe_api import PlatformEc2ImageBuilderGetcontainerrecipeApiOrStr


class ContainerRecipeSummary(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the container recipe."""

    container_type: Optional[ContainerTypeEc2ImageBuilderListcontainerrecipesApiOrStr] = Field(
        default=UNSET, alias="containerType"
    )
    """Specifies the type of container, such as "Docker"."""

    name: Optional[str] = UNSET
    """The name of the container recipe."""

    platform: Optional[PlatformEc2ImageBuilderGetcontainerrecipeApiOrStr] = UNSET
    """The system platform for the container. Container recipes support only the Linux and Windows platforms."""

    owner: Optional[str] = UNSET
    """The owner of the container recipe."""

    parent_image: Optional[str] = Field(default=UNSET, alias="parentImage")
    """The base image for the container recipe."""

    date_created: Optional[str] = Field(default=UNSET, alias="dateCreated")
    """The date when this container recipe was created."""

    instance_image: Optional[str] = Field(default=UNSET, alias="instanceImage")
    """The base image for a container build and test instance. This can contain an AMI ID or it can specify an Amazon
    Web Services Systems Manager (SSM) Parameter Store Parameter, prefixed by ssm:, followed by the parameter name or
    ARN. If not specified, Image Builder uses the appropriate ECS-optimized AMI as a base image."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags that are attached to the container recipe."""


class ContainerRecipeSummaryDict(TypedDict):
    arn: NotRequired[str]
    container_type: NotRequired[ContainerTypeEc2ImageBuilderListcontainerrecipesApiOrStr]
    name: NotRequired[str]
    platform: NotRequired[PlatformEc2ImageBuilderGetcontainerrecipeApiOrStr]
    owner: NotRequired[str]
    parent_image: NotRequired[str]
    date_created: NotRequired[str]
    instance_image: NotRequired[str]
    tags: NotRequired[dict[str, str]]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .target_container_repository import TargetContainerRepository, TargetContainerRepositoryDict


class ContainerDistributionConfiguration(SdkBaseModel):
    description: Optional[str] = UNSET
    """The description of the container distribution configuration."""

    container_tags: Optional[list[str]] = Field(default=UNSET, alias="containerTags")
    """Tags that Image Builder applies to the distributed container image in the target repository. These are repository
    image tags, not resource tags."""

    target_repository: TargetContainerRepository = Field(alias="targetRepository")


class ContainerDistributionConfigurationDict(TypedDict):
    description: NotRequired[str]
    container_tags: NotRequired[list[str]]
    target_repository: TargetContainerRepositoryDict

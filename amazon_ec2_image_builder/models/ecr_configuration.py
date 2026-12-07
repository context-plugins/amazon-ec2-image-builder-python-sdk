from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EcrConfiguration(SdkBaseModel):
    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The name of the container repository where Image Builder pushes the container image for the vulnerability scan.
    Provide the repository name only (a namespace path is allowed, but not the registry hostname); the repository must
    already exist in your account. If you don't specify a repository name, Image Builder creates the default repository
    image-builder-image-scanning-repository in your account."""

    container_tags: Optional[list[str]] = Field(default=UNSET, alias="containerTags")
    """Tags for Image Builder to apply to the output container image that Amazon Inspector scans. Tags can help you
    identify and manage your scanned images."""


class EcrConfigurationDict(TypedDict):
    repository_name: NotRequired[str]
    container_tags: NotRequired[list[str]]

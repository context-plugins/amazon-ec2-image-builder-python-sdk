from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TargetContainerRepository(SdkBaseModel):
    service: Literal["ECR"] = "ECR"
    """Specifies the service in which this image was registered."""

    repository_name: str = Field(alias="repositoryName")
    """The name of the container repository where the output container image is stored. Provide the repository name only
    (a namespace path such as team-a/my-repo is allowed, but not the registry hostname)."""


class TargetContainerRepositoryDict(TypedDict):
    service: Literal["ECR"]
    repository_name: str

from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ami import Ami, AmiDict
from .container import Container, ContainerDict


class OutputResources(SdkBaseModel):
    amis: Optional[list[Ami]] = UNSET
    """The Amazon EC2 AMIs created by this image. The list contains one entry per AMI, including copies that
    distribution created in each target Amazon Web Services Region and account."""

    containers: Optional[list[Container]] = UNSET
    """The container images that Image Builder created when it built this image, stored in the output Amazon ECR
    repository."""


class OutputResourcesDict(TypedDict):
    amis: NotRequired[list[AmiDict]]
    containers: NotRequired[list[ContainerDict]]

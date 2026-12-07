from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Container(SdkBaseModel):
    region: Optional[str] = UNSET
    """Containers and container images are Region-specific. This is the Region context for the container."""

    image_uris: Optional[list[str]] = Field(default=UNSET, alias="imageUris")
    """A list of URIs for containers created in the context Region."""


class ContainerDict(TypedDict):
    region: NotRequired[str]
    image_uris: NotRequired[list[str]]

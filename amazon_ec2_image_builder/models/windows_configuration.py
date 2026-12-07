from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WindowsConfiguration(SdkBaseModel):
    image_index: int = Field(alias="imageIndex")
    """The 1-based index that specifies which Windows edition to install from a multi-edition Windows ISO file. A
    Windows ISO can contain a .wim file with multiple image indexes, each representing a different edition."""


class WindowsConfigurationDict(TypedDict):
    image_index: int

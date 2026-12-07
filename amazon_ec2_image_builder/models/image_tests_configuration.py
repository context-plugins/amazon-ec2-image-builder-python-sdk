from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImageTestsConfiguration(SdkBaseModel):
    image_tests_enabled: Optional[bool] = Field(default=UNSET, alias="imageTestsEnabled")
    """Specifies whether tests run after building the image. When enabled, tests run after the image build and before
    image distribution. Defaults to true."""

    timeout_minutes: Optional[int] = Field(default=UNSET, alias="timeoutMinutes")
    """The maximum time in minutes that tests are permitted to run. If you don't specify a value, Image Builder stores
    and returns 720. The timeout property is not currently active. This value is ignored."""


class ImageTestsConfigurationDict(TypedDict):
    image_tests_enabled: NotRequired[bool]
    timeout_minutes: NotRequired[int]

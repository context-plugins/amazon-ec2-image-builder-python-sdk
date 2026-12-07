from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AutoDisablePolicy(SdkBaseModel):
    failure_count: int = Field(alias="failureCount")
    """The number of consecutive scheduled image pipeline executions that must fail before Image Builder automatically
    disables the pipeline."""


class AutoDisablePolicyDict(TypedDict):
    failure_count: int

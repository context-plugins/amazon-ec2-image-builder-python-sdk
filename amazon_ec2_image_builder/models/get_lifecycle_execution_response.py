from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lifecycle_execution import LifecycleExecution, LifecycleExecutionDict


class GetLifecycleExecutionResponse(SdkBaseModel):
    lifecycle_execution: Optional[LifecycleExecution] = Field(default=UNSET, alias="lifecycleExecution")


class GetLifecycleExecutionResponseDict(TypedDict):
    lifecycle_execution: NotRequired[LifecycleExecutionDict]

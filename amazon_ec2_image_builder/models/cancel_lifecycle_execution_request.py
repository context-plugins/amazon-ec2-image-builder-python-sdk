from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CancelLifecycleExecutionRequest(SdkBaseModel):
    lifecycle_execution_id: str = Field(alias="lifecycleExecutionId")
    """Identifies the specific runtime instance of the image lifecycle to cancel."""

    client_token: str = Field(alias="clientToken")
    """A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you
    retry a request with the same client token, Image Builder returns the original response without running the
    operation again. For more information, see Ensuring idempotency in the Amazon EC2 API Reference."""


class CancelLifecycleExecutionRequestDict(TypedDict):
    lifecycle_execution_id: str
    client_token: str

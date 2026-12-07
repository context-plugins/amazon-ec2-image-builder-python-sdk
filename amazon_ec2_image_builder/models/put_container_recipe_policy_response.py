from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutContainerRecipePolicyResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    container_recipe_arn: Optional[str] = Field(default=UNSET, alias="containerRecipeArn")
    """The Amazon Resource Name (ARN) of the container recipe that this policy was applied to."""


class PutContainerRecipePolicyResponseDict(TypedDict):
    request_id: NotRequired[str]
    container_recipe_arn: NotRequired[str]

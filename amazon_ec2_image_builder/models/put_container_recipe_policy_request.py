from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutContainerRecipePolicyRequest(SdkBaseModel):
    container_recipe_arn: str = Field(alias="containerRecipeArn")
    """The Amazon Resource Name (ARN) of the container recipe that this policy should be applied to."""

    policy: str
    """The policy to apply to the container recipe."""


class PutContainerRecipePolicyRequestDict(TypedDict):
    container_recipe_arn: str
    policy: str

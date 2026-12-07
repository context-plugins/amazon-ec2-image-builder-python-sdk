from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutImageRecipePolicyRequest(SdkBaseModel):
    image_recipe_arn: str = Field(alias="imageRecipeArn")
    """The Amazon Resource Name (ARN) of the image recipe that this policy should be applied to."""

    policy: str
    """The policy to apply."""


class PutImageRecipePolicyRequestDict(TypedDict):
    image_recipe_arn: str
    policy: str

from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutImagePolicyRequest(SdkBaseModel):
    image_arn: str = Field(alias="imageArn")
    """The Amazon Resource Name (ARN) of the image that this policy should be applied to."""

    policy: str
    """The resource policy to apply to the image, as a JSON policy document. Image Builder validates the policy with
    Amazon Web Services RAM before applying it, and rejects invalid policies with InvalidParameterValueException."""


class PutImagePolicyRequestDict(TypedDict):
    image_arn: str
    policy: str

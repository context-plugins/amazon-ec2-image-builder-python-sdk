from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_state import ImageState, ImageStateDict


class Ami(SdkBaseModel):
    region: Optional[str] = UNSET
    """The Amazon Web Services Region of the Amazon EC2 AMI."""

    image: Optional[str] = UNSET
    """The AMI ID of the Amazon EC2 AMI."""

    name: Optional[str] = UNSET
    """The name of the Amazon EC2 AMI."""

    description: Optional[str] = UNSET
    """The description of the Amazon EC2 AMI. Minimum and maximum length are in characters."""

    state: Optional[ImageState] = UNSET
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The account ID of the owner of the AMI."""


class AmiDict(TypedDict):
    region: NotRequired[str]
    image: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    state: NotRequired[ImageStateDict]
    account_id: NotRequired[str]

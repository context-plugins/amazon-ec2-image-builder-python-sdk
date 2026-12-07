from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RemediationRecommendation(SdkBaseModel):
    text: Optional[str] = UNSET
    """The recommended course of action to remediate the finding."""

    url: Optional[str] = UNSET
    """A link to more information about the recommended remediation for this vulnerability."""


class RemediationRecommendationDict(TypedDict):
    text: NotRequired[str]
    url: NotRequired[str]

from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .remediation_recommendation import RemediationRecommendation, RemediationRecommendationDict


class Remediation(SdkBaseModel):
    recommendation: Optional[RemediationRecommendation] = UNSET


class RemediationDict(TypedDict):
    recommendation: NotRequired[RemediationRecommendationDict]

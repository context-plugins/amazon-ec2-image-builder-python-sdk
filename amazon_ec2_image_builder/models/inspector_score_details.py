from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cvss_score_details import CvssScoreDetails, CvssScoreDetailsDict


class InspectorScoreDetails(SdkBaseModel):
    adjusted_cvss: Optional[CvssScoreDetails] = Field(default=UNSET, alias="adjustedCvss")


class InspectorScoreDetailsDict(TypedDict):
    adjusted_cvss: NotRequired[CvssScoreDetailsDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cvss_score_adjustment import CvssScoreAdjustment, CvssScoreAdjustmentDict


class CvssScoreDetails(SdkBaseModel):
    score_source: Optional[str] = Field(default=UNSET, alias="scoreSource")
    """The source for the CVSS score."""

    cvss_source: Optional[str] = Field(default=UNSET, alias="cvssSource")
    """The source of the CVSS data that the Amazon Inspector score for the finding is based on, for example NVD or a
    vendor security feed."""

    version: Optional[str] = UNSET
    """The CVSS version that generated the score."""

    score: Optional[float] = UNSET
    """The CVSS score."""

    scoring_vector: Optional[str] = Field(default=UNSET, alias="scoringVector")
    """A vector that measures the severity of the vulnerability."""

    adjustments: Optional[list[CvssScoreAdjustment]] = UNSET
    """The adjustments that Amazon Inspector applied to the base CVSS score to produce its own score for the finding.
    The list is empty when Amazon Inspector made no adjustments."""


class CvssScoreDetailsDict(TypedDict):
    score_source: NotRequired[str]
    cvss_source: NotRequired[str]
    version: NotRequired[str]
    score: NotRequired[float]
    scoring_vector: NotRequired[str]
    adjustments: NotRequired[list[CvssScoreAdjustmentDict]]

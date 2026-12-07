from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CvssScore(SdkBaseModel):
    base_score: Optional[float] = Field(default=UNSET, alias="baseScore")
    """The CVSS base score."""

    scoring_vector: Optional[str] = Field(default=UNSET, alias="scoringVector")
    """The vector string of the CVSS score."""

    version: Optional[str] = UNSET
    """The CVSS version that generated the score."""

    source: Optional[str] = UNSET
    """The source of the CVSS score."""


class CvssScoreDict(TypedDict):
    base_score: NotRequired[float]
    scoring_vector: NotRequired[str]
    version: NotRequired[str]
    source: NotRequired[str]

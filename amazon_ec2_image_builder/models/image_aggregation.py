from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .severity_counts import SeverityCounts, SeverityCountsDict


class ImageAggregation(SdkBaseModel):
    image_build_version_arn: Optional[str] = Field(default=UNSET, alias="imageBuildVersionArn")
    """The Amazon Resource Name (ARN) that identifies the image for this aggregation."""

    severity_counts: Optional[SeverityCounts] = Field(default=UNSET, alias="severityCounts")


class ImageAggregationDict(TypedDict):
    image_build_version_arn: NotRequired[str]
    severity_counts: NotRequired[SeverityCountsDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .severity_counts import SeverityCounts, SeverityCountsDict


class ImagePipelineAggregation(SdkBaseModel):
    image_pipeline_arn: Optional[str] = Field(default=UNSET, alias="imagePipelineArn")
    """The Amazon Resource Name (ARN) that identifies the image pipeline for this aggregation."""

    severity_counts: Optional[SeverityCounts] = Field(default=UNSET, alias="severityCounts")


class ImagePipelineAggregationDict(TypedDict):
    image_pipeline_arn: NotRequired[str]
    severity_counts: NotRequired[SeverityCountsDict]

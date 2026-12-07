from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_aggregation import AccountAggregation, AccountAggregationDict
from .image_aggregation import ImageAggregation, ImageAggregationDict
from .image_pipeline_aggregation import ImagePipelineAggregation, ImagePipelineAggregationDict
from .vulnerability_id_aggregation import VulnerabilityIdAggregation, VulnerabilityIdAggregationDict


class ImageScanFindingAggregation(SdkBaseModel):
    account_aggregation: Optional[AccountAggregation] = Field(default=UNSET, alias="accountAggregation")
    image_aggregation: Optional[ImageAggregation] = Field(default=UNSET, alias="imageAggregation")
    image_pipeline_aggregation: Optional[ImagePipelineAggregation] = Field(
        default=UNSET, alias="imagePipelineAggregation"
    )
    vulnerability_id_aggregation: Optional[VulnerabilityIdAggregation] = Field(
        default=UNSET, alias="vulnerabilityIdAggregation"
    )


class ImageScanFindingAggregationDict(TypedDict):
    account_aggregation: NotRequired[AccountAggregationDict]
    image_aggregation: NotRequired[ImageAggregationDict]
    image_pipeline_aggregation: NotRequired[ImagePipelineAggregationDict]
    vulnerability_id_aggregation: NotRequired[VulnerabilityIdAggregationDict]

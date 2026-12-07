from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_scan_finding_aggregation import ImageScanFindingAggregation, ImageScanFindingAggregationDict


class ListImageScanFindingAggregationsResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    aggregation_type: Optional[str] = Field(default=UNSET, alias="aggregationType")
    """The aggregation type specifies what type of key is used to group the image scan findings. Image Builder returns
    results based on the request filter. If you didn't specify a filter in the request, the type defaults to accountId.
    Aggregation types accountId imageBuildVersionArn imagePipelineArn vulnerabilityId Each aggregation includes counts
    by severity level for medium severity and higher level findings, plus a total for all of the findings for each key
    value."""

    responses: Optional[list[ImageScanFindingAggregation]] = UNSET
    """An array of image scan finding aggregations that match the filter criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token used for paginated responses. When this field isn't empty, there are additional elements that the
    service hasn't included in this request. Use this token with the next request to retrieve additional objects."""


class ListImageScanFindingAggregationsResponseDict(TypedDict):
    request_id: NotRequired[str]
    aggregation_type: NotRequired[str]
    responses: NotRequired[list[ImageScanFindingAggregationDict]]
    next_token: NotRequired[str]

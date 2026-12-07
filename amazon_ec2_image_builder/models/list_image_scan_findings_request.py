from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_scan_findings_filter import ImageScanFindingsFilter, ImageScanFindingsFilterDict


class ListImageScanFindingsRequest(SdkBaseModel):
    filters: Optional[list[ImageScanFindingsFilter]] = UNSET
    """An array of name value pairs that you can use to filter your results. You can use the following filters to
    streamline results: imageBuildVersionArn – Filters findings by the image build version that was scanned.
    imagePipelineArn – Filters findings by the pipeline that created the scanned image. vulnerabilityId – Filters
    findings by vulnerability ID, for example a CVE ID. severity – Filters findings by severity level. If you don't
    request a filter, then all findings in your account are listed."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items to return in a single request. If you don't specify a value, Image Builder returns up
    to 25 items. The largest page size that you can request is 100 items. A page can contain fewer items than the
    maximum, with a nextToken to continue paging."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to specify where to start paginating. Use the nextToken value from a previously truncated response."""


class ListImageScanFindingsRequestDict(TypedDict):
    filters: NotRequired[list[ImageScanFindingsFilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]

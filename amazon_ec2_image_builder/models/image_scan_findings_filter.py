from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImageScanFindingsFilter(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the image scan finding filter. Filter names are case-sensitive. Valid filter names are:
    imageBuildVersionArn – Filters findings by the image build version that was scanned. imagePipelineArn – Filters
    findings by the pipeline that created the scanned image. vulnerabilityId – Filters findings by vulnerability ID, for
    example a CVE ID. severity – Filters findings by severity level."""

    values: Optional[list[str]] = UNSET
    """The filter values. Filter values are case-sensitive."""


class ImageScanFindingsFilterDict(TypedDict):
    name: NotRequired[str]
    values: NotRequired[list[str]]

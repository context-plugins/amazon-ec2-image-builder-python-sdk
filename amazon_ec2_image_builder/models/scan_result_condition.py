from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.maximum_severity_label import MaximumSeverityLabelOrStr


class ScanResultCondition(SdkBaseModel):
    maximum_severity_label: MaximumSeverityLabelOrStr = Field(alias="maximumSeverityLabel")
    """The maximum severity allowed for findings on the output AMI. A finding above this severity fails the image,
    unless fixAvailable excludes it. Valid values are INFORMATIONAL, LOW, MEDIUM, and HIGH. A CRITICAL finding that
    counts always fails the image."""

    fix_available: Optional[bool] = Field(default=UNSET, alias="fixAvailable")
    """Specifies whether only findings that have a fix available count toward maximumSeverityLabel. When false, Image
    Builder counts every finding. The default is true."""


class ScanResultConditionDict(TypedDict):
    maximum_severity_label: MaximumSeverityLabelOrStr
    fix_available: NotRequired[bool]

from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_image_scan_state import StatusImageScanStateOrStr


class ImageScanState(SdkBaseModel):
    status: Optional[StatusImageScanStateOrStr] = UNSET
    """The current state of vulnerability scans for the image. The scan starts as PENDING and moves through SCANNING and
    COLLECTING to COMPLETED. Image Builder sets the status to ABANDONED if the image reaches a terminal state before the
    scan finding collection completes. A scan can also end as FAILED or TIMED_OUT."""

    reason: Optional[str] = UNSET
    """The reason for the scan status for the image."""


class ImageScanStateDict(TypedDict):
    status: NotRequired[StatusImageScanStateOrStr]
    reason: NotRequired[str]

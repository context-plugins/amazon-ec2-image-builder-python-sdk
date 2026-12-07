from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ecr_configuration import EcrConfiguration, EcrConfigurationDict
from .enums.image_scanning_type import ImageScanningTypeOrStr
from .scan_result_condition import ScanResultCondition, ScanResultConditionDict


class ImageScanningConfiguration(SdkBaseModel):
    image_scanning_enabled: Optional[bool] = Field(default=UNSET, alias="imageScanningEnabled")
    """Specifies whether Amazon Inspector scans for vulnerabilities when you create a new image. You must also enable
    image tests. For AMI output, imageScanningTypes sets whether Amazon Inspector scans the test instance or the output
    AMI. For container output, Amazon Inspector scans the container image that Image Builder pushes to the Amazon ECR
    repository from your ecrConfiguration settings. To use container image scans, you must activate Amazon Inspector for
    Amazon ECR scanning in your account. The Image Builder ListImageScanFindings operation returns the findings of these
    scans."""

    ecr_configuration: Optional[EcrConfiguration] = Field(default=UNSET, alias="ecrConfiguration")
    image_scanning_types: Optional[list[ImageScanningTypeOrStr]] = Field(default=UNSET, alias="imageScanningTypes")
    """The type of vulnerability scan that Image Builder runs for AMI output when imageScanningEnabled is true. Specify
    a single value. If you omit imageScanningTypes, Image Builder uses TEST_INSTANCE_CVE. The scan types work as
    follows: With TEST_INSTANCE_CVE, Amazon Inspector scans the test instance during image tests. To use this scan, you
    must activate Amazon Inspector for Amazon EC2 scanning in your account. The Image Builder ListImageScanFindings
    operation returns the findings. With ON_DEMAND_AMI_CVE, Amazon Inspector starts an on-demand scan of the output AMI
    during image tests. To use this sc"""

    scan_result_condition: Optional[ScanResultCondition] = Field(default=UNSET, alias="scanResultCondition")


class ImageScanningConfigurationDict(TypedDict):
    image_scanning_enabled: NotRequired[bool]
    ecr_configuration: NotRequired[EcrConfigurationDict]
    image_scanning_types: NotRequired[list[ImageScanningTypeOrStr]]
    scan_result_condition: NotRequired[ScanResultConditionDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .inspector_score_details import InspectorScoreDetails, InspectorScoreDetailsDict
from .package_vulnerability_details import PackageVulnerabilityDetails, PackageVulnerabilityDetailsDict
from .remediation import Remediation, RemediationDict


class ImageScanFinding(SdkBaseModel):
    aws_account_id: Optional[str] = Field(default=UNSET, alias="awsAccountId")
    """The Amazon Web Services account ID that's associated with the finding."""

    image_build_version_arn: Optional[str] = Field(default=UNSET, alias="imageBuildVersionArn")
    """The Amazon Resource Name (ARN) of the image build version that's associated with the finding."""

    image_pipeline_arn: Optional[str] = Field(default=UNSET, alias="imagePipelineArn")
    """The Amazon Resource Name (ARN) of the image pipeline that's associated with the finding."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of the finding. Image Builder looks for findings of the type PACKAGE_VULNERABILITY that apply to output
    images, and excludes other types."""

    description: Optional[str] = UNSET
    """The description of the finding."""

    title: Optional[str] = UNSET
    """The title of the finding."""

    remediation: Optional[Remediation] = UNSET
    severity: Optional[str] = UNSET
    """The severity of the finding. For more information, see Severity levels for Amazon Inspector findings in the
    Amazon Inspector User Guide."""

    first_observed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="firstObservedAt")
    """The date and time when the finding was first observed."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp when the finding was last updated."""

    inspector_score: Optional[float] = Field(default=UNSET, alias="inspectorScore")
    """The score that Amazon Inspector assigned for the finding."""

    inspector_score_details: Optional[InspectorScoreDetails] = Field(default=UNSET, alias="inspectorScoreDetails")
    package_vulnerability_details: Optional[PackageVulnerabilityDetails] = Field(
        default=UNSET, alias="packageVulnerabilityDetails"
    )
    fix_available: Optional[str] = Field(default=UNSET, alias="fixAvailable")
    """Details about whether a fix is available for any of the packages that are identified in the finding through a
    version update. Valid values include: YES – A fix is available for all of the packages identified in the finding. NO
    – No fix is available. PARTIAL – A fix is available for some, but not all, of the packages identified in the
    finding."""


class ImageScanFindingDict(TypedDict):
    aws_account_id: NotRequired[str]
    image_build_version_arn: NotRequired[str]
    image_pipeline_arn: NotRequired[str]
    type_: NotRequired[str]
    description: NotRequired[str]
    title: NotRequired[str]
    remediation: NotRequired[RemediationDict]
    severity: NotRequired[str]
    first_observed_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    inspector_score: NotRequired[float]
    inspector_score_details: NotRequired[InspectorScoreDetailsDict]
    package_vulnerability_details: NotRequired[PackageVulnerabilityDetailsDict]
    fix_available: NotRequired[str]

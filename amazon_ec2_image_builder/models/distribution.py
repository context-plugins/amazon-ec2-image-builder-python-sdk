from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ami_distribution_configuration import AmiDistributionConfiguration, AmiDistributionConfigurationDict
from .container_distribution_configuration import (
    ContainerDistributionConfiguration,
    ContainerDistributionConfigurationDict,
)
from .fast_launch_configuration import FastLaunchConfiguration, FastLaunchConfigurationDict
from .launch_template_configuration import LaunchTemplateConfiguration, LaunchTemplateConfigurationDict
from .s3_export_configuration import S3ExportConfiguration, S3ExportConfigurationDict
from .ssm_parameter_configuration import SsmParameterConfiguration, SsmParameterConfigurationDict


class Distribution(SdkBaseModel):
    region: str
    """The target Region."""

    ami_distribution_configuration: Optional[AmiDistributionConfiguration] = Field(
        default=UNSET, alias="amiDistributionConfiguration"
    )
    container_distribution_configuration: Optional[ContainerDistributionConfiguration] = Field(
        default=UNSET, alias="containerDistributionConfiguration"
    )
    license_configuration_arns: Optional[list[str]] = Field(default=UNSET, alias="licenseConfigurationArns")
    """The License Manager Configuration to associate with the AMI in the specified Region."""

    launch_template_configurations: Optional[list[LaunchTemplateConfiguration]] = Field(
        default=UNSET, alias="launchTemplateConfigurations"
    )
    """A group of launchTemplateConfiguration settings that apply to image distribution for specified accounts."""

    s3_export_configuration: Optional[S3ExportConfiguration] = Field(default=UNSET, alias="s3ExportConfiguration")
    fast_launch_configurations: Optional[list[FastLaunchConfiguration]] = Field(
        default=UNSET, alias="fastLaunchConfigurations"
    )
    """The Windows faster-launching configurations to use for AMI distribution."""

    ssm_parameter_configurations: Optional[list[SsmParameterConfiguration]] = Field(
        default=UNSET, alias="ssmParameterConfigurations"
    )
    """Contains settings to update Amazon Web Services Systems Manager (SSM) Parameter Store Parameters with output AMI
    IDs from the build by target Region."""


class DistributionDict(TypedDict):
    region: str
    ami_distribution_configuration: NotRequired[AmiDistributionConfigurationDict]
    container_distribution_configuration: NotRequired[ContainerDistributionConfigurationDict]
    license_configuration_arns: NotRequired[list[str]]
    launch_template_configurations: NotRequired[list[LaunchTemplateConfigurationDict]]
    s3_export_configuration: NotRequired[S3ExportConfigurationDict]
    fast_launch_configurations: NotRequired[list[FastLaunchConfigurationDict]]
    ssm_parameter_configurations: NotRequired[list[SsmParameterConfigurationDict]]

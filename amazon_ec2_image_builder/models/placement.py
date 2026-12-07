from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.tenancy import TenancyOrStr


class Placement(SdkBaseModel):
    availability_zone: Optional[str] = Field(default=UNSET, alias="availabilityZone")
    """The Availability Zone where your build and test instances will launch."""

    tenancy: Optional[TenancyOrStr] = UNSET
    """The tenancy of the instance. An instance with a tenancy of dedicated runs on single-tenant hardware. An instance
    with a tenancy of host runs on a Dedicated Host. If tenancy is set to host, then you can optionally specify one
    target for placement – either host ID or host resource group ARN. If automatic placement is enabled for your host,
    and you don't specify any placement target, Amazon EC2 will try to find an available host for your build and test
    instances."""

    host_id: Optional[str] = Field(default=UNSET, alias="hostId")
    """The ID of the Dedicated Host on which build and test instances run. This only applies if tenancy is host."""

    host_resource_group_arn: Optional[str] = Field(default=UNSET, alias="hostResourceGroupArn")
    """The Amazon Resource Name (ARN) of the host resource group in which to launch build and test instances. This only
    applies if tenancy is host."""


class PlacementDict(TypedDict):
    availability_zone: NotRequired[str]
    tenancy: NotRequired[TenancyOrStr]
    host_id: NotRequired[str]
    host_resource_group_arn: NotRequired[str]

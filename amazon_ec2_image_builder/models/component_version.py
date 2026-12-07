from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.platform_ec2_image_builder_importcomponent_api import PlatformEc2ImageBuilderImportcomponentApiOrStr
from .enums.status_ec2_image_builder_list_components_api import StatusEc2ImageBuilderListComponentsApiOrStr
from .enums.type_ec2_image_builder_list_components_api import TypeEc2ImageBuilderListComponentsApiOrStr
from .product_code_list_item import ProductCodeListItem, ProductCodeListItemDict


class ComponentVersion(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the component. Semantic versioning is included in each object's Amazon Resource
    Name (ARN), at the level that applies to that object as follows: Versionless ARNs and Name ARNs do not include
    specific values in any of the nodes. The nodes are either left off entirely, or they are specified as wildcards, for
    example: x.x.x. Version ARNs have only the first three nodes: .. Build version ARNs have all four nodes, and point
    to a specific build for a specific version of an object."""

    name: Optional[str] = UNSET
    """The name of the component."""

    version: Optional[str] = UNSET
    """The semantic version of the component. The semantic version has four nodes: ../. You can assign values for the
    first three, and can filter on all of them. Assignment: For the first three nodes, you can assign any positive
    integer value, including zero. The upper limit is 2^30-1, or 1073741823, for each node. Image Builder automatically
    assigns the build number to the fourth node. Patterns: You can use any numeric pattern that adheres to the
    assignment requirements for the nodes that you can assign. For example, you might choose a software version pattern,
    such as 1.0.0, or a date, such as 2021"""

    description: Optional[str] = UNSET
    """The description of the component."""

    platform: Optional[PlatformEc2ImageBuilderImportcomponentApiOrStr] = UNSET
    """The platform of the component."""

    supported_os_versions: Optional[list[str]] = Field(default=UNSET, alias="supportedOsVersions")
    """The operating system (OS) version supported by the component. If OS information is available, Image Builder
    performs a prefix match against the base image OS version during image recipe creation."""

    type_: Optional[TypeEc2ImageBuilderListComponentsApiOrStr] = Field(default=UNSET, alias="type")
    """The type of the component denotes whether the component is used to build the image or only to test it."""

    owner: Optional[str] = UNSET
    """The owner of the component. The value is your account ID for components that you own, the sharing account's ID
    for shared components, or Amazon, ThirdParty, or AWSMarketplace."""

    date_created: Optional[str] = Field(default=UNSET, alias="dateCreated")
    """The date that the component was created."""

    status: Optional[StatusEc2ImageBuilderListComponentsApiOrStr] = UNSET
    """Describes the current status of the component version."""

    product_codes: Optional[list[ProductCodeListItem]] = Field(default=UNSET, alias="productCodes")
    """Contains product codes that are used for billing purposes for Amazon Web Services Marketplace components."""


class ComponentVersionDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    version: NotRequired[str]
    description: NotRequired[str]
    platform: NotRequired[PlatformEc2ImageBuilderImportcomponentApiOrStr]
    supported_os_versions: NotRequired[list[str]]
    type_: NotRequired[TypeEc2ImageBuilderListComponentsApiOrStr]
    owner: NotRequired[str]
    date_created: NotRequired[str]
    status: NotRequired[StatusEc2ImageBuilderListComponentsApiOrStr]
    product_codes: NotRequired[list[ProductCodeListItemDict]]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .component_parameter_detail import ComponentParameterDetail, ComponentParameterDetailDict
from .component_state import ComponentState, ComponentStateDict
from .enums.platform import PlatformOrStr
from .enums.type import TypeOrStr
from .product_code_list_item import ProductCodeListItem, ProductCodeListItemDict


class Component(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the component."""

    name: Optional[str] = UNSET
    """The name of the component."""

    version: Optional[str] = UNSET
    """The version of the component."""

    description: Optional[str] = UNSET
    """The description of the component."""

    change_description: Optional[str] = Field(default=UNSET, alias="changeDescription")
    """Describes what change has been made in this version of the component, or what makes this version different from
    other versions of the component."""

    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="type")
    """The component type specifies whether Image Builder uses the component to build the image or only to test it."""

    platform: Optional[PlatformOrStr] = UNSET
    """The operating system platform of the component."""

    supported_os_versions: Optional[list[str]] = Field(default=UNSET, alias="supportedOsVersions")
    """The operating system (OS) version supported by the component. If the OS information is available, Image Builder
    performs a prefix match against the base image OS version during image recipe creation."""

    state: Optional[ComponentState] = UNSET
    parameters: Optional[list[ComponentParameterDetail]] = UNSET
    """Contains parameter details for each of the parameters that the component document defined for the component."""

    owner: Optional[str] = UNSET
    """The owner of the component. The value is your account ID for components that you own, the sharing account's ID
    for shared components, or Amazon, ThirdParty, or AWSMarketplace."""

    data: Optional[str] = UNSET
    """Component data contains the YAML document content for the component."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The KMS key identifier used to encrypt the component. This can be either the Key ARN or the Alias ARN. For more
    information, see Key identifiers (KeyId) in the Key Management Service Developer Guide."""

    encrypted: Optional[bool] = UNSET
    """Indicates whether the component data is encrypted at rest. Image Builder encrypts all component data at rest, so
    this value is always true. This field is retained for backward compatibility."""

    date_created: Optional[str] = Field(default=UNSET, alias="dateCreated")
    """The date that Image Builder created the component."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags that apply to the component."""

    publisher: Optional[str] = UNSET
    """Contains the name of the publisher if this is a third-party component. Otherwise, this property is empty."""

    obfuscate: Optional[bool] = UNSET
    """Indicates whether component source is hidden from view in the console, and from component detail results for API,
    CLI, or SDK operations."""

    product_codes: Optional[list[ProductCodeListItem]] = Field(default=UNSET, alias="productCodes")
    """Contains product codes that are used for billing purposes for Amazon Web Services Marketplace components."""


class ComponentDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    version: NotRequired[str]
    description: NotRequired[str]
    change_description: NotRequired[str]
    type_: NotRequired[TypeOrStr]
    platform: NotRequired[PlatformOrStr]
    supported_os_versions: NotRequired[list[str]]
    state: NotRequired[ComponentStateDict]
    parameters: NotRequired[list[ComponentParameterDetailDict]]
    owner: NotRequired[str]
    data: NotRequired[str]
    kms_key_id: NotRequired[str]
    encrypted: NotRequired[bool]
    date_created: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    publisher: NotRequired[str]
    obfuscate: NotRequired[bool]
    product_codes: NotRequired[list[ProductCodeListItemDict]]

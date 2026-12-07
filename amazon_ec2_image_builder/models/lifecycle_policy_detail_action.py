from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_ec2_image_builder_operations_api import TypeEc2ImageBuilderOperationsApiOrStr
from .lifecycle_policy_detail_action_include_resources import (
    LifecyclePolicyDetailActionIncludeResources,
    LifecyclePolicyDetailActionIncludeResourcesDict,
)


class LifecyclePolicyDetailAction(SdkBaseModel):
    type_: TypeEc2ImageBuilderOperationsApiOrStr = Field(alias="type")
    """Specifies the lifecycle action to take. DELETE deletes the image resource and, with includeResources, also
    removes distributed AMIs, snapshots, or container images. DEPRECATE and DISABLE set the corresponding status on the
    image resource and, if includeResources.amis is set, on its distributed AMIs."""

    include_resources: Optional[LifecyclePolicyDetailActionIncludeResources] = Field(
        default=UNSET, alias="includeResources"
    )


class LifecyclePolicyDetailActionDict(TypedDict):
    type_: TypeEc2ImageBuilderOperationsApiOrStr
    include_resources: NotRequired[LifecyclePolicyDetailActionIncludeResourcesDict]

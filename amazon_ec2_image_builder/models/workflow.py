from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_workflow import TypeWorkflowOrStr
from .workflow_parameter_detail import WorkflowParameterDetail, WorkflowParameterDetailDict
from .workflow_state import WorkflowState, WorkflowStateDict


class Workflow(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the workflow resource."""

    name: Optional[str] = UNSET
    """The name of the workflow resource."""

    version: Optional[str] = UNSET
    """The workflow resource version. Workflow resources are immutable. To make a change, you can clone a workflow or
    create a new version."""

    description: Optional[str] = UNSET
    """The description of the workflow."""

    change_description: Optional[str] = Field(default=UNSET, alias="changeDescription")
    """Describes what change has been made in this version of the workflow, or what makes this version different from
    other versions of the workflow."""

    type_: Optional[TypeWorkflowOrStr] = Field(default=UNSET, alias="type")
    """The image creation stage that the workflow applies to."""

    state: Optional[WorkflowState] = UNSET
    owner: Optional[str] = UNSET
    """The owner of the workflow resource."""

    data: Optional[str] = UNSET
    """Contains the YAML document content for the workflow."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The KMS key identifier used to encrypt the workflow resource. This can be either the Key ARN or the Alias ARN.
    For more information, see Key identifiers (KeyId) in the Key Management Service Developer Guide."""

    date_created: Optional[str] = Field(default=UNSET, alias="dateCreated")
    """The timestamp when Image Builder created the workflow resource."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags that apply to the workflow resource."""

    parameters: Optional[list[WorkflowParameterDetail]] = UNSET
    """An array of input parameters that the image workflow uses to control actions or configure settings."""


class WorkflowDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    version: NotRequired[str]
    description: NotRequired[str]
    change_description: NotRequired[str]
    type_: NotRequired[TypeWorkflowOrStr]
    state: NotRequired[WorkflowStateDict]
    owner: NotRequired[str]
    data: NotRequired[str]
    kms_key_id: NotRequired[str]
    date_created: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    parameters: NotRequired[list[WorkflowParameterDetailDict]]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_create_workflow_request import TypeCreateWorkflowRequestOrStr


class CreateWorkflowRequest(SdkBaseModel):
    name: str
    """The name of the workflow to create. Image Builder generates the workflow ARN from a normalized form of the name,
    so names that differ only in case, spaces, or underscores count as the same name. If a workflow with the same name
    and semantic version already exists in your account in the same Amazon Web Services Region, the request creates a
    new build version for it. If the content is also identical to the latest build version, the request fails because
    the workflow already exists."""

    semantic_version: str = Field(alias="semanticVersion")
    """The semantic version of this workflow resource. The semantic version syntax adheres to the following rules. The
    semantic version has four nodes: ../. You can assign values for the first three, and can filter on all of them.
    Assignment: For the first three nodes, you can assign any positive integer value, including zero. The upper limit is
    2^30-1, or 1073741823, for each node. Image Builder automatically assigns the build number to the fourth node.
    Patterns: You can use any numeric pattern that adheres to the assignment requirements for the nodes that you can
    assign. For example, you might choo"""

    description: Optional[str] = UNSET
    """Describes the workflow."""

    change_description: Optional[str] = Field(default=UNSET, alias="changeDescription")
    """Describes what change has been made in this version of the workflow, or what makes this version different from
    other versions of the workflow."""

    data: Optional[str] = UNSET
    """The UTF-8 encoded YAML document content for the workflow, up to 16,000 characters. For larger documents, store
    the document in Amazon S3 and specify the uri property instead. You must specify exactly one of the data or uri
    properties."""

    uri: Optional[str] = UNSET
    """The uri of a YAML workflow document file stored in Amazon S3. This must be an S3 URL (s3://bucket/key), and you
    must have permission to access the S3 bucket it points to. A workflow document that you provide from Amazon S3 can
    be up to your service quota for workflow size. Alternatively, you can specify the YAML document inline, using the
    workflow data property. You must specify exactly one of the data or uri properties."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The Amazon Resource Name (ARN) that uniquely identifies the KMS key used to encrypt this workflow resource. This
    can be either the Key ARN or the Alias ARN. For more information, see Key identifiers (KeyId) in the Key Management
    Service Developer Guide. If you don't specify a key, Image Builder encrypts the workflow document with a KMS key
    that Image Builder owns."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags that apply to the workflow resource."""

    client_token: str = Field(alias="clientToken")
    """A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you
    retry a request with the same client token, Image Builder returns the original response without running the
    operation again. For more information, see Ensuring idempotency in the Amazon EC2 API Reference."""

    type_: TypeCreateWorkflowRequestOrStr = Field(alias="type")
    """The image creation stage that this workflow applies to. Image Builder validates the workflow document steps
    against the stage you specify."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="dryRun")
    """Validates the required permissions and request parameters without performing the operation. If validation
    succeeds, the operation returns a DryRunOperationException error response."""


class CreateWorkflowRequestDict(TypedDict):
    name: str
    semantic_version: str
    description: NotRequired[str]
    change_description: NotRequired[str]
    data: NotRequired[str]
    uri: NotRequired[str]
    kms_key_id: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    client_token: str
    type_: TypeCreateWorkflowRequestOrStr
    dry_run: NotRequired[bool]

from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.cancel_lifecycle_execution_error import (
    CancelLifecycleExecutionErrorBody,
    cancel_lifecycle_execution_error_mapper,
)
from ..errors.create_lifecycle_policy_error import CreateLifecyclePolicyErrorBody, create_lifecycle_policy_error_mapper
from ..errors.create_workflow_error import CreateWorkflowErrorBody, create_workflow_error_mapper
from ..errors.delete_lifecycle_policy_error import DeleteLifecyclePolicyErrorBody, delete_lifecycle_policy_error_mapper
from ..errors.delete_workflow_error import DeleteWorkflowErrorBody, delete_workflow_error_mapper
from ..errors.distribute_image_error import DistributeImageErrorBody, distribute_image_error_mapper
from ..errors.get_lifecycle_execution_error import GetLifecycleExecutionErrorBody, get_lifecycle_execution_error_mapper
from ..errors.get_lifecycle_policy_error import GetLifecyclePolicyErrorBody, get_lifecycle_policy_error_mapper
from ..errors.get_marketplace_resource_error import (
    GetMarketplaceResourceErrorBody,
    get_marketplace_resource_error_mapper,
)
from ..errors.get_workflow_error import GetWorkflowErrorBody, get_workflow_error_mapper
from ..errors.import_disk_image_error import ImportDiskImageErrorBody, import_disk_image_error_mapper
from ..errors.list_lifecycle_execution_resources_error import (
    ListLifecycleExecutionResourcesErrorBody,
    list_lifecycle_execution_resources_error_mapper,
)
from ..errors.list_lifecycle_executions_error import (
    ListLifecycleExecutionsErrorBody,
    list_lifecycle_executions_error_mapper,
)
from ..errors.list_lifecycle_policies_error import ListLifecyclePoliciesErrorBody, list_lifecycle_policies_error_mapper
from ..errors.list_waiting_workflow_steps_error import (
    ListWaitingWorkflowStepsErrorBody,
    list_waiting_workflow_steps_error_mapper,
)
from ..errors.list_workflow_build_versions_error import (
    ListWorkflowBuildVersionsErrorBody,
    list_workflow_build_versions_error_mapper,
)
from ..errors.list_workflows_error import ListWorkflowsErrorBody, list_workflows_error_mapper
from ..errors.retry_image_error import RetryImageErrorBody, retry_image_error_mapper
from ..errors.send_workflow_step_action_error import (
    SendWorkflowStepActionErrorBody,
    send_workflow_step_action_error_mapper,
)
from ..errors.start_resource_state_update_error import (
    StartResourceStateUpdateErrorBody,
    start_resource_state_update_error_mapper,
)
from ..errors.update_lifecycle_policy_error import UpdateLifecyclePolicyErrorBody, update_lifecycle_policy_error_mapper
from ..models.cancel_lifecycle_execution_request import (
    CancelLifecycleExecutionRequest,
    CancelLifecycleExecutionRequestDict,
)
from ..models.cancel_lifecycle_execution_response import CancelLifecycleExecutionResponse
from ..models.create_lifecycle_policy_request import CreateLifecyclePolicyRequest, CreateLifecyclePolicyRequestDict
from ..models.create_lifecycle_policy_response import CreateLifecyclePolicyResponse
from ..models.create_workflow_request import CreateWorkflowRequest, CreateWorkflowRequestDict
from ..models.create_workflow_response import CreateWorkflowResponse
from ..models.delete_lifecycle_policy_response import DeleteLifecyclePolicyResponse
from ..models.delete_workflow_response import DeleteWorkflowResponse
from ..models.distribute_image_request import DistributeImageRequest, DistributeImageRequestDict
from ..models.distribute_image_response import DistributeImageResponse
from ..models.get_lifecycle_execution_response import GetLifecycleExecutionResponse
from ..models.get_lifecycle_policy_response import GetLifecyclePolicyResponse
from ..models.get_marketplace_resource_request import GetMarketplaceResourceRequest, GetMarketplaceResourceRequestDict
from ..models.get_marketplace_resource_response import GetMarketplaceResourceResponse
from ..models.get_workflow_response import GetWorkflowResponse
from ..models.import_disk_image_request import ImportDiskImageRequest, ImportDiskImageRequestDict
from ..models.import_disk_image_response import ImportDiskImageResponse
from ..models.list_lifecycle_execution_resources_request import (
    ListLifecycleExecutionResourcesRequest,
    ListLifecycleExecutionResourcesRequestDict,
)
from ..models.list_lifecycle_execution_resources_response import ListLifecycleExecutionResourcesResponse
from ..models.list_lifecycle_executions_request import (
    ListLifecycleExecutionsRequest,
    ListLifecycleExecutionsRequestDict,
)
from ..models.list_lifecycle_executions_response import ListLifecycleExecutionsResponse
from ..models.list_lifecycle_policies_request import ListLifecyclePoliciesRequest, ListLifecyclePoliciesRequestDict
from ..models.list_lifecycle_policies_response import ListLifecyclePoliciesResponse
from ..models.list_waiting_workflow_steps_request import (
    ListWaitingWorkflowStepsRequest,
    ListWaitingWorkflowStepsRequestDict,
)
from ..models.list_waiting_workflow_steps_response import ListWaitingWorkflowStepsResponse
from ..models.list_workflow_build_versions_request import (
    ListWorkflowBuildVersionsRequest,
    ListWorkflowBuildVersionsRequestDict,
)
from ..models.list_workflow_build_versions_response import ListWorkflowBuildVersionsResponse
from ..models.list_workflows_request import ListWorkflowsRequest, ListWorkflowsRequestDict
from ..models.list_workflows_response import ListWorkflowsResponse
from ..models.retry_image_request import RetryImageRequest, RetryImageRequestDict
from ..models.retry_image_response import RetryImageResponse
from ..models.send_workflow_step_action_request import SendWorkflowStepActionRequest, SendWorkflowStepActionRequestDict
from ..models.send_workflow_step_action_response import SendWorkflowStepActionResponse
from ..models.start_resource_state_update_request import (
    StartResourceStateUpdateRequest,
    StartResourceStateUpdateRequestDict,
)
from ..models.start_resource_state_update_response import StartResourceStateUpdateResponse
from ..models.update_lifecycle_policy_request import UpdateLifecyclePolicyRequest, UpdateLifecyclePolicyRequestDict
from ..models.update_lifecycle_policy_response import UpdateLifecyclePolicyResponse
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def cancel_lifecycle_execution(
        self,
        *,
        body: CancelLifecycleExecutionRequest | CancelLifecycleExecutionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CancelLifecycleExecutionResponse:
        """Cancels a lifecycle execution – a single run of lifecycle actions that a lifecycle policy or a
        StartResourceStateUpdate request started. You can only cancel an execution that hasn't reached a terminal state.
        Cancellation is asynchronous and doesn't undo completed lifecycle actions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidRequestException; ResourceInUseException ForbiddenException ServiceException
                ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.cancel_lifecycle_execution(body=body, request_options=request_options))

    def create_lifecycle_policy(
        self,
        *,
        body: CreateLifecyclePolicyRequest | CreateLifecyclePolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateLifecyclePolicyResponse:
        """Creates a lifecycle policy resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidRequestException; ResourceAlreadyExistsException; ResourceInUseException DryRunOperationException
                ForbiddenException ServiceException ServiceQuotaExceededException ServiceUnavailableException ``error``
                is ``ClientException | ServiceQuotaExceededException | ForbiddenException | DryRunOperationException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.create_lifecycle_policy(body=body, request_options=request_options))

    def create_workflow(
        self,
        *,
        body: CreateWorkflowRequest | CreateWorkflowRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateWorkflowResponse:
        """Creates a new workflow or a new version of an existing workflow. If a workflow with the same name and
        semantic version already exists, and your request changes its configuration, Image Builder creates a new build
        version. If the configuration is identical to the latest build version, the request fails because that workflow
        configuration already exists.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidParameterCombinationException; InvalidRequestException; InvalidVersionNumberException;
                ResourceInUseException DryRunOperationException ForbiddenException ServiceException
                ServiceQuotaExceededException ServiceUnavailableException ``error`` is ``ClientException |
                ServiceQuotaExceededException | ForbiddenException | DryRunOperationException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.create_workflow(body=body, request_options=request_options))

    def delete_lifecycle_policy(
        self, lifecycle_policy_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteLifecyclePolicyResponse:
        """Deletes the specified lifecycle policy resource. Deleting the policy removes its schedule, so no further
        lifecycle runs occur for that policy. If a lifecycle execution is in progress for the policy, Image Builder
        cancels it. Deletion doesn't revert actions that the policy already applied to your resources.

        Args:
            lifecycle_policy_arn: The Amazon Resource Name (ARN) of the lifecycle policy resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException;
                ResourceDependencyException ForbiddenException ServiceException ServiceUnavailableException ``error`` is
                ``ClientException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_lifecycle_policy(lifecycle_policy_arn, request_options=request_options)
        )

    def delete_workflow(
        self, workflow_build_version_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteWorkflowResponse:
        """Deletes a specific workflow resource. You can't delete a workflow build version while an image pipeline
        references it. The request fails with ResourceDependencyException.

        Args:
            workflow_build_version_arn: The Amazon Resource Name (ARN) of the workflow resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException;
                ResourceDependencyException ForbiddenException ServiceException ServiceUnavailableException ``error`` is
                ``ClientException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_workflow(workflow_build_version_arn, request_options=request_options)
        )

    def distribute_image(
        self,
        *,
        body: DistributeImageRequest | DistributeImageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DistributeImageResponse:
        """Distributes an existing AMI to target Regions and accounts without running the full image build process. This
        operation only runs the distribution phase on an image that has already been built.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException CallRateLimitExceededException; TooManyRequestsException
                ClientException; IdempotentParameterMismatchException; InvalidRequestException; ResourceInUseException
                ResourceNotFoundException ServiceException ServiceQuotaExceededException ServiceUnavailableException
                ``error`` is ``ClientException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.distribute_image(body=body, request_options=request_options))

    def get_lifecycle_execution(
        self, lifecycle_execution_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetLifecycleExecutionResponse:
        """Retrieves runtime information for a lifecycle execution – a single run of lifecycle actions that a lifecycle
        policy or a StartResourceStateUpdate request started.

        Args:
            lifecycle_execution_id: The unique identifier for a runtime instance of the lifecycle policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.get_lifecycle_execution(lifecycle_execution_id, request_options=request_options)
        )

    def get_lifecycle_policy(
        self, lifecycle_policy_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetLifecyclePolicyResponse:
        """Retrieves details for the specified image lifecycle policy.

        Args:
            lifecycle_policy_arn: Specifies the Amazon Resource Name (ARN) of the image lifecycle policy resource to
                get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.get_lifecycle_policy(lifecycle_policy_arn, request_options=request_options)
        )

    def get_marketplace_resource(
        self,
        *,
        body: GetMarketplaceResourceRequest | GetMarketplaceResourceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetMarketplaceResourceResponse:
        """Verifies the subscription and performs resource dependency checks on the requested Amazon Web Services
        Marketplace resource. The caller must be entitled to the resource. For Amazon Web Services Marketplace
        components, the response contains fields to download the components and their artifacts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.get_marketplace_resource(body=body, request_options=request_options))

    def get_workflow(
        self, workflow_build_version_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetWorkflowResponse:
        """Retrieves a workflow resource object.

        Args:
            workflow_build_version_arn: The Amazon Resource Name (ARN) of the workflow resource that you want to get.
                You can specify a build version ARN, or a version ARN with or without wildcards (x) in its version
                segments. Image Builder resolves version and wildcard ARNs to the most recent matching build version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.get_workflow(workflow_build_version_arn, request_options=request_options))

    def import_disk_image(
        self,
        *,
        body: ImportDiskImageRequest | ImportDiskImageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ImportDiskImageResponse:
        """Imports a Windows operating system image from a verified Microsoft ISO disk file. The following disk images
        are supported: Windows 11 Enterprise The response returns as soon as Image Builder creates the new image
        resource in the PENDING state. The conversion from ISO file to AMI then runs asynchronously on an EC2 instance
        that Image Builder launches with the specified infrastructure configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException ServiceException ServiceUnavailableException
                TooManyRequestsException ``error`` is ``ClientException | AccessDeniedException |
                TooManyRequestsException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.import_disk_image(body=body, request_options=request_options))

    def list_lifecycle_execution_resources(
        self,
        *,
        body: ListLifecycleExecutionResourcesRequest | ListLifecycleExecutionResourcesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListLifecycleExecutionResourcesResponse:
        """Lists resources that the runtime instance of the image lifecycle identified for lifecycle actions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidPaginationTokenException;
                InvalidRequestException ForbiddenException ServiceException ServiceUnavailableException ``error`` is
                ``ClientException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.list_lifecycle_execution_resources(body=body, request_options=request_options)
        )

    def list_lifecycle_executions(
        self,
        *,
        body: ListLifecycleExecutionsRequest | ListLifecycleExecutionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListLifecycleExecutionsResponse:
        """Retrieves the lifecycle runtime history for the specified resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidPaginationTokenException;
                InvalidRequestException ForbiddenException ServiceException ServiceUnavailableException ``error`` is
                ``ClientException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.list_lifecycle_executions(body=body, request_options=request_options))

    def list_lifecycle_policies(
        self,
        *,
        body: ListLifecyclePoliciesRequest | ListLifecyclePoliciesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListLifecyclePoliciesResponse:
        """Retrieves a list of lifecycle policies in your Amazon Web Services account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidPaginationTokenException;
                InvalidRequestException ForbiddenException ServiceException ServiceUnavailableException ``error`` is
                ``ClientException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.list_lifecycle_policies(body=body, request_options=request_options))

    def list_waiting_workflow_steps(
        self,
        *,
        body: ListWaitingWorkflowStepsRequest | ListWaitingWorkflowStepsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListWaitingWorkflowStepsResponse:
        """Lists the workflow steps in your Amazon Web Services account that have paused at a WaitForAction step, and
        are waiting for you to respond. To send a response, call SendWorkflowStepAction.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidPaginationTokenException;
                InvalidRequestException ForbiddenException ServiceException ServiceUnavailableException ``error`` is
                ``ClientException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.list_waiting_workflow_steps(body=body, request_options=request_options))

    def list_workflow_build_versions(
        self,
        *,
        body: ListWorkflowBuildVersionsRequest | ListWorkflowBuildVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListWorkflowBuildVersionsResponse:
        """Returns a list of build versions for a specific workflow resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidPaginationTokenException;
                InvalidRequestException ForbiddenException ServiceException ServiceUnavailableException ``error`` is
                ``ClientException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.list_workflow_build_versions(body=body, request_options=request_options))

    def list_workflows(
        self,
        *,
        body: ListWorkflowsRequest | ListWorkflowsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListWorkflowsResponse:
        """Lists workflow versions based on filtering parameters. To list the build versions of a specific workflow
        version, call ListWorkflowBuildVersions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidPaginationTokenException;
                InvalidRequestException ForbiddenException ServiceException ServiceUnavailableException ``error`` is
                ``ClientException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.list_workflows(body=body, request_options=request_options))

    def retry_image(
        self,
        *,
        body: RetryImageRequest | RetryImageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RetryImageResponse:
        """Retries a failed or canceled image build without rebuilding the phases that already completed. The image
        re-runs asynchronously in place: the same build version returns to the test or distribution phase where it
        failed and continues from there. No new image build version is created. Retry is only supported for AMI-based
        images.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidRequestException; ResourceInUseException ForbiddenException ServiceException
                ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.retry_image(body=body, request_options=request_options))

    def send_workflow_step_action(
        self,
        *,
        body: SendWorkflowStepActionRequest | SendWorkflowStepActionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SendWorkflowStepActionResponse:
        """Sends an action to a workflow step that has paused at a WaitForAction step, so that image creation can
        continue. To find the steps that are waiting for an action, call ListWaitingWorkflowSteps.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidParameterValueException; InvalidRequestException; ResourceInUseException ForbiddenException
                ResourceNotFoundException ServiceException ServiceUnavailableException ``error`` is ``ClientException |
                ForbiddenException | ResourceNotFoundException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.send_workflow_step_action(body=body, request_options=request_options))

    def start_resource_state_update(
        self,
        *,
        body: StartResourceStateUpdateRequest | StartResourceStateUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartResourceStateUpdateResponse:
        """Begins an ad-hoc state change for the specified image build version. This is a one-time operation - if you
        schedule the update, it runs only once. If the request includes underlying resources, or schedules the update
        far enough in the future, Image Builder runs the update as an asynchronous lifecycle execution and returns its
        identifier. Otherwise, for target states other than DELETED, the state change applies immediately. If a request
        that starts a lifecycle execution arrives while the image already has one in progress, Image Builder rejects it.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidRequestException; ResourceInUseException ForbiddenException ResourceNotFoundException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                ResourceNotFoundException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.start_resource_state_update(body=body, request_options=request_options))

    def update_lifecycle_policy(
        self,
        *,
        body: UpdateLifecyclePolicyRequest | UpdateLifecyclePolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateLifecyclePolicyResponse:
        """Updates the specified lifecycle policy. The request replaces the existing policy configuration rather than
        merging changes, so re-specify every setting that you want to keep. The resourceType must match the existing
        policy's value.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidParameterCombinationException; InvalidRequestException; ResourceInUseException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.update_lifecycle_policy(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def cancel_lifecycle_execution(
        self,
        *,
        body: CancelLifecycleExecutionRequest | CancelLifecycleExecutionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CancelLifecycleExecutionResponse:
        """Cancels a lifecycle execution – a single run of lifecycle actions that a lifecycle policy or a
        StartResourceStateUpdate request started. You can only cancel an execution that hasn't reached a terminal state.
        Cancellation is asynchronous and doesn't undo completed lifecycle actions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidRequestException; ResourceInUseException ForbiddenException ServiceException
                ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_lifecycle_execution(body=body, request_options=request_options)
        )

    async def create_lifecycle_policy(
        self,
        *,
        body: CreateLifecyclePolicyRequest | CreateLifecyclePolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateLifecyclePolicyResponse:
        """Creates a lifecycle policy resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidRequestException; ResourceAlreadyExistsException; ResourceInUseException DryRunOperationException
                ForbiddenException ServiceException ServiceQuotaExceededException ServiceUnavailableException ``error``
                is ``ClientException | ServiceQuotaExceededException | ForbiddenException | DryRunOperationException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.create_lifecycle_policy(body=body, request_options=request_options))

    async def create_workflow(
        self,
        *,
        body: CreateWorkflowRequest | CreateWorkflowRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateWorkflowResponse:
        """Creates a new workflow or a new version of an existing workflow. If a workflow with the same name and
        semantic version already exists, and your request changes its configuration, Image Builder creates a new build
        version. If the configuration is identical to the latest build version, the request fails because that workflow
        configuration already exists.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidParameterCombinationException; InvalidRequestException; InvalidVersionNumberException;
                ResourceInUseException DryRunOperationException ForbiddenException ServiceException
                ServiceQuotaExceededException ServiceUnavailableException ``error`` is ``ClientException |
                ServiceQuotaExceededException | ForbiddenException | DryRunOperationException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.create_workflow(body=body, request_options=request_options))

    async def delete_lifecycle_policy(
        self, lifecycle_policy_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteLifecyclePolicyResponse:
        """Deletes the specified lifecycle policy resource. Deleting the policy removes its schedule, so no further
        lifecycle runs occur for that policy. If a lifecycle execution is in progress for the policy, Image Builder
        cancels it. Deletion doesn't revert actions that the policy already applied to your resources.

        Args:
            lifecycle_policy_arn: The Amazon Resource Name (ARN) of the lifecycle policy resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException;
                ResourceDependencyException ForbiddenException ServiceException ServiceUnavailableException ``error`` is
                ``ClientException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_lifecycle_policy(lifecycle_policy_arn, request_options=request_options)
        )

    async def delete_workflow(
        self, workflow_build_version_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteWorkflowResponse:
        """Deletes a specific workflow resource. You can't delete a workflow build version while an image pipeline
        references it. The request fails with ResourceDependencyException.

        Args:
            workflow_build_version_arn: The Amazon Resource Name (ARN) of the workflow resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException;
                ResourceDependencyException ForbiddenException ServiceException ServiceUnavailableException ``error`` is
                ``ClientException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_workflow(workflow_build_version_arn, request_options=request_options)
        )

    async def distribute_image(
        self,
        *,
        body: DistributeImageRequest | DistributeImageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DistributeImageResponse:
        """Distributes an existing AMI to target Regions and accounts without running the full image build process. This
        operation only runs the distribution phase on an image that has already been built.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; ForbiddenException CallRateLimitExceededException; TooManyRequestsException
                ClientException; IdempotentParameterMismatchException; InvalidRequestException; ResourceInUseException
                ResourceNotFoundException ServiceException ServiceQuotaExceededException ServiceUnavailableException
                ``error`` is ``ClientException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.distribute_image(body=body, request_options=request_options))

    async def get_lifecycle_execution(
        self, lifecycle_execution_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetLifecycleExecutionResponse:
        """Retrieves runtime information for a lifecycle execution – a single run of lifecycle actions that a lifecycle
        policy or a StartResourceStateUpdate request started.

        Args:
            lifecycle_execution_id: The unique identifier for a runtime instance of the lifecycle policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_lifecycle_execution(
                lifecycle_execution_id, request_options=request_options
            ),
        )

    async def get_lifecycle_policy(
        self, lifecycle_policy_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetLifecyclePolicyResponse:
        """Retrieves details for the specified image lifecycle policy.

        Args:
            lifecycle_policy_arn: Specifies the Amazon Resource Name (ARN) of the image lifecycle policy resource to
                get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_lifecycle_policy(lifecycle_policy_arn, request_options=request_options)
        )

    async def get_marketplace_resource(
        self,
        *,
        body: GetMarketplaceResourceRequest | GetMarketplaceResourceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetMarketplaceResourceResponse:
        """Verifies the subscription and performs resource dependency checks on the requested Amazon Web Services
        Marketplace resource. The caller must be entitled to the resource. For Amazon Web Services Marketplace
        components, the response contains fields to download the components and their artifacts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_marketplace_resource(body=body, request_options=request_options)
        )

    async def get_workflow(
        self, workflow_build_version_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetWorkflowResponse:
        """Retrieves a workflow resource object.

        Args:
            workflow_build_version_arn: The Amazon Resource Name (ARN) of the workflow resource that you want to get.
                You can specify a build version ARN, or a version ARN with or without wildcards (x) in its version
                segments. Image Builder resolves version and wildcard ARNs to the most recent matching build version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_workflow(workflow_build_version_arn, request_options=request_options)
        )

    async def import_disk_image(
        self,
        *,
        body: ImportDiskImageRequest | ImportDiskImageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ImportDiskImageResponse:
        """Imports a Windows operating system image from a verified Microsoft ISO disk file. The following disk images
        are supported: Windows 11 Enterprise The response returns as soon as Image Builder creates the new image
        resource in the PENDING state. The conversion from ISO file to AMI then runs asynchronously on an EC2 instance
        that Image Builder launches with the specified infrastructure configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientException ServiceException ServiceUnavailableException
                TooManyRequestsException ``error`` is ``ClientException | AccessDeniedException |
                TooManyRequestsException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.import_disk_image(body=body, request_options=request_options))

    async def list_lifecycle_execution_resources(
        self,
        *,
        body: ListLifecycleExecutionResourcesRequest | ListLifecycleExecutionResourcesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListLifecycleExecutionResourcesResponse:
        """Lists resources that the runtime instance of the image lifecycle identified for lifecycle actions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidPaginationTokenException;
                InvalidRequestException ForbiddenException ServiceException ServiceUnavailableException ``error`` is
                ``ClientException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_lifecycle_execution_resources(body=body, request_options=request_options)
        )

    async def list_lifecycle_executions(
        self,
        *,
        body: ListLifecycleExecutionsRequest | ListLifecycleExecutionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListLifecycleExecutionsResponse:
        """Retrieves the lifecycle runtime history for the specified resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidPaginationTokenException;
                InvalidRequestException ForbiddenException ServiceException ServiceUnavailableException ``error`` is
                ``ClientException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_lifecycle_executions(body=body, request_options=request_options)
        )

    async def list_lifecycle_policies(
        self,
        *,
        body: ListLifecyclePoliciesRequest | ListLifecyclePoliciesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListLifecyclePoliciesResponse:
        """Retrieves a list of lifecycle policies in your Amazon Web Services account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidPaginationTokenException;
                InvalidRequestException ForbiddenException ServiceException ServiceUnavailableException ``error`` is
                ``ClientException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.list_lifecycle_policies(body=body, request_options=request_options))

    async def list_waiting_workflow_steps(
        self,
        *,
        body: ListWaitingWorkflowStepsRequest | ListWaitingWorkflowStepsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListWaitingWorkflowStepsResponse:
        """Lists the workflow steps in your Amazon Web Services account that have paused at a WaitForAction step, and
        are waiting for you to respond. To send a response, call SendWorkflowStepAction.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidPaginationTokenException;
                InvalidRequestException ForbiddenException ServiceException ServiceUnavailableException ``error`` is
                ``ClientException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_waiting_workflow_steps(body=body, request_options=request_options)
        )

    async def list_workflow_build_versions(
        self,
        *,
        body: ListWorkflowBuildVersionsRequest | ListWorkflowBuildVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListWorkflowBuildVersionsResponse:
        """Returns a list of build versions for a specific workflow resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidPaginationTokenException;
                InvalidRequestException ForbiddenException ServiceException ServiceUnavailableException ``error`` is
                ``ClientException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_workflow_build_versions(body=body, request_options=request_options)
        )

    async def list_workflows(
        self,
        *,
        body: ListWorkflowsRequest | ListWorkflowsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListWorkflowsResponse:
        """Lists workflow versions based on filtering parameters. To list the build versions of a specific workflow
        version, call ListWorkflowBuildVersions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidPaginationTokenException;
                InvalidRequestException ForbiddenException ServiceException ServiceUnavailableException ``error`` is
                ``ClientException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.list_workflows(body=body, request_options=request_options))

    async def retry_image(
        self,
        *,
        body: RetryImageRequest | RetryImageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RetryImageResponse:
        """Retries a failed or canceled image build without rebuilding the phases that already completed. The image
        re-runs asynchronously in place: the same build version returns to the test or distribution phase where it
        failed and continues from there. No new image build version is created. Retry is only supported for AMI-based
        images.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidRequestException; ResourceInUseException ForbiddenException ServiceException
                ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.retry_image(body=body, request_options=request_options))

    async def send_workflow_step_action(
        self,
        *,
        body: SendWorkflowStepActionRequest | SendWorkflowStepActionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SendWorkflowStepActionResponse:
        """Sends an action to a workflow step that has paused at a WaitForAction step, so that image creation can
        continue. To find the steps that are waiting for an action, call ListWaitingWorkflowSteps.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidParameterValueException; InvalidRequestException; ResourceInUseException ForbiddenException
                ResourceNotFoundException ServiceException ServiceUnavailableException ``error`` is ``ClientException |
                ForbiddenException | ResourceNotFoundException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.send_workflow_step_action(body=body, request_options=request_options)
        )

    async def start_resource_state_update(
        self,
        *,
        body: StartResourceStateUpdateRequest | StartResourceStateUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartResourceStateUpdateResponse:
        """Begins an ad-hoc state change for the specified image build version. This is a one-time operation - if you
        schedule the update, it runs only once. If the request includes underlying resources, or schedules the update
        far enough in the future, Image Builder runs the update as an asynchronous lifecycle execution and returns its
        identifier. Otherwise, for target states other than DELETED, the state change applies immediately. If a request
        that starts a lifecycle execution arrives while the image already has one in progress, Image Builder rejects it.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidRequestException; ResourceInUseException ForbiddenException ResourceNotFoundException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                ResourceNotFoundException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_resource_state_update(body=body, request_options=request_options)
        )

    async def update_lifecycle_policy(
        self,
        *,
        body: UpdateLifecyclePolicyRequest | UpdateLifecyclePolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateLifecyclePolicyResponse:
        """Updates the specified lifecycle policy. The request replaces the existing policy configuration rather than
        merging changes, so re-specify every setting that you want to keep. The resourceType must match the existing
        policy's value.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidParameterCombinationException; InvalidRequestException; ResourceInUseException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.update_lifecycle_policy(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_lifecycle_execution(
        self,
        *,
        body: CancelLifecycleExecutionRequest | CancelLifecycleExecutionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CancelLifecycleExecutionResponse, CancelLifecycleExecutionErrorBody]:
        """Cancels a lifecycle execution – a single run of lifecycle actions that a lifecycle policy or a
        StartResourceStateUpdate request started. You can only cancel an execution that hasn't reached a terminal state.
        Cancellation is asynchronous and doesn't undo completed lifecycle actions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/CancelLifecycleExecution"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CancelLifecycleExecutionRequest | CancelLifecycleExecutionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CancelLifecycleExecutionResponse],
            error_mapper=cancel_lifecycle_execution_error_mapper,
            request_options=request_options,
        )

    def create_lifecycle_policy(
        self,
        *,
        body: CreateLifecyclePolicyRequest | CreateLifecyclePolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateLifecyclePolicyResponse, CreateLifecyclePolicyErrorBody]:
        """Creates a lifecycle policy resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/CreateLifecyclePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateLifecyclePolicyRequest | CreateLifecyclePolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateLifecyclePolicyResponse],
            error_mapper=create_lifecycle_policy_error_mapper,
            request_options=request_options,
        )

    def create_workflow(
        self,
        *,
        body: CreateWorkflowRequest | CreateWorkflowRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWorkflowResponse, CreateWorkflowErrorBody]:
        """Creates a new workflow or a new version of an existing workflow. If a workflow with the same name and
        semantic version already exists, and your request changes its configuration, Image Builder creates a new build
        version. If the configuration is identical to the latest build version, the request fails because that workflow
        configuration already exists.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/CreateWorkflow"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateWorkflowRequest | CreateWorkflowRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateWorkflowResponse],
            error_mapper=create_workflow_error_mapper,
            request_options=request_options,
        )

    def delete_lifecycle_policy(
        self, lifecycle_policy_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteLifecyclePolicyResponse, DeleteLifecyclePolicyErrorBody]:
        """Deletes the specified lifecycle policy resource. Deleting the policy removes its schedule, so no further
        lifecycle runs occur for that policy. If a lifecycle execution is in progress for the policy, Image Builder
        cancels it. Deletion doesn't revert actions that the policy already applied to your resources.

        Args:
            lifecycle_policy_arn: The Amazon Resource Name (ARN) of the lifecycle policy resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/DeleteLifecyclePolicy"),
            query_params=[param[str]("lifecyclePolicyArn", lifecycle_policy_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteLifecyclePolicyResponse],
            error_mapper=delete_lifecycle_policy_error_mapper,
            request_options=request_options,
        )

    def delete_workflow(
        self, workflow_build_version_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteWorkflowResponse, DeleteWorkflowErrorBody]:
        """Deletes a specific workflow resource. You can't delete a workflow build version while an image pipeline
        references it. The request fails with ResourceDependencyException.

        Args:
            workflow_build_version_arn: The Amazon Resource Name (ARN) of the workflow resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/DeleteWorkflow"),
            query_params=[param[str]("workflowBuildVersionArn", workflow_build_version_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteWorkflowResponse],
            error_mapper=delete_workflow_error_mapper,
            request_options=request_options,
        )

    def distribute_image(
        self,
        *,
        body: DistributeImageRequest | DistributeImageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DistributeImageResponse, DistributeImageErrorBody]:
        """Distributes an existing AMI to target Regions and accounts without running the full image build process. This
        operation only runs the distribution phase on an image that has already been built.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/DistributeImage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DistributeImageRequest | DistributeImageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DistributeImageResponse],
            error_mapper=distribute_image_error_mapper,
            request_options=request_options,
        )

    def get_lifecycle_execution(
        self, lifecycle_execution_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetLifecycleExecutionResponse, GetLifecycleExecutionErrorBody]:
        """Retrieves runtime information for a lifecycle execution – a single run of lifecycle actions that a lifecycle
        policy or a StartResourceStateUpdate request started.

        Args:
            lifecycle_execution_id: The unique identifier for a runtime instance of the lifecycle policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetLifecycleExecution"),
            query_params=[param[str]("lifecycleExecutionId", lifecycle_execution_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetLifecycleExecutionResponse],
            error_mapper=get_lifecycle_execution_error_mapper,
            request_options=request_options,
        )

    def get_lifecycle_policy(
        self, lifecycle_policy_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetLifecyclePolicyResponse, GetLifecyclePolicyErrorBody]:
        """Retrieves details for the specified image lifecycle policy.

        Args:
            lifecycle_policy_arn: Specifies the Amazon Resource Name (ARN) of the image lifecycle policy resource to
                get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetLifecyclePolicy"),
            query_params=[param[str]("lifecyclePolicyArn", lifecycle_policy_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetLifecyclePolicyResponse],
            error_mapper=get_lifecycle_policy_error_mapper,
            request_options=request_options,
        )

    def get_marketplace_resource(
        self,
        *,
        body: GetMarketplaceResourceRequest | GetMarketplaceResourceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMarketplaceResourceResponse, GetMarketplaceResourceErrorBody]:
        """Verifies the subscription and performs resource dependency checks on the requested Amazon Web Services
        Marketplace resource. The caller must be entitled to the resource. For Amazon Web Services Marketplace
        components, the response contains fields to download the components and their artifacts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/GetMarketplaceResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetMarketplaceResourceRequest | GetMarketplaceResourceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMarketplaceResourceResponse],
            error_mapper=get_marketplace_resource_error_mapper,
            request_options=request_options,
        )

    def get_workflow(
        self, workflow_build_version_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetWorkflowResponse, GetWorkflowErrorBody]:
        """Retrieves a workflow resource object.

        Args:
            workflow_build_version_arn: The Amazon Resource Name (ARN) of the workflow resource that you want to get.
                You can specify a build version ARN, or a version ARN with or without wildcards (x) in its version
                segments. Image Builder resolves version and wildcard ARNs to the most recent matching build version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetWorkflow"),
            query_params=[param[str]("workflowBuildVersionArn", workflow_build_version_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetWorkflowResponse],
            error_mapper=get_workflow_error_mapper,
            request_options=request_options,
        )

    def import_disk_image(
        self,
        *,
        body: ImportDiskImageRequest | ImportDiskImageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ImportDiskImageResponse, ImportDiskImageErrorBody]:
        """Imports a Windows operating system image from a verified Microsoft ISO disk file. The following disk images
        are supported: Windows 11 Enterprise The response returns as soon as Image Builder creates the new image
        resource in the PENDING state. The conversion from ISO file to AMI then runs asynchronously on an EC2 instance
        that Image Builder launches with the specified infrastructure configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ImportDiskImage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ImportDiskImageRequest | ImportDiskImageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ImportDiskImageResponse],
            error_mapper=import_disk_image_error_mapper,
            request_options=request_options,
        )

    def list_lifecycle_execution_resources(
        self,
        *,
        body: ListLifecycleExecutionResourcesRequest | ListLifecycleExecutionResourcesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLifecycleExecutionResourcesResponse, ListLifecycleExecutionResourcesErrorBody]:
        """Lists resources that the runtime instance of the image lifecycle identified for lifecycle actions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListLifecycleExecutionResources"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListLifecycleExecutionResourcesRequest | ListLifecycleExecutionResourcesRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListLifecycleExecutionResourcesResponse],
            error_mapper=list_lifecycle_execution_resources_error_mapper,
            request_options=request_options,
        )

    def list_lifecycle_executions(
        self,
        *,
        body: ListLifecycleExecutionsRequest | ListLifecycleExecutionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLifecycleExecutionsResponse, ListLifecycleExecutionsErrorBody]:
        """Retrieves the lifecycle runtime history for the specified resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListLifecycleExecutions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListLifecycleExecutionsRequest | ListLifecycleExecutionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListLifecycleExecutionsResponse],
            error_mapper=list_lifecycle_executions_error_mapper,
            request_options=request_options,
        )

    def list_lifecycle_policies(
        self,
        *,
        body: ListLifecyclePoliciesRequest | ListLifecyclePoliciesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLifecyclePoliciesResponse, ListLifecyclePoliciesErrorBody]:
        """Retrieves a list of lifecycle policies in your Amazon Web Services account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListLifecyclePolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListLifecyclePoliciesRequest | ListLifecyclePoliciesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListLifecyclePoliciesResponse],
            error_mapper=list_lifecycle_policies_error_mapper,
            request_options=request_options,
        )

    def list_waiting_workflow_steps(
        self,
        *,
        body: ListWaitingWorkflowStepsRequest | ListWaitingWorkflowStepsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWaitingWorkflowStepsResponse, ListWaitingWorkflowStepsErrorBody]:
        """Lists the workflow steps in your Amazon Web Services account that have paused at a WaitForAction step, and
        are waiting for you to respond. To send a response, call SendWorkflowStepAction.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListWaitingWorkflowSteps"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListWaitingWorkflowStepsRequest | ListWaitingWorkflowStepsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListWaitingWorkflowStepsResponse],
            error_mapper=list_waiting_workflow_steps_error_mapper,
            request_options=request_options,
        )

    def list_workflow_build_versions(
        self,
        *,
        body: ListWorkflowBuildVersionsRequest | ListWorkflowBuildVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkflowBuildVersionsResponse, ListWorkflowBuildVersionsErrorBody]:
        """Returns a list of build versions for a specific workflow resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListWorkflowBuildVersions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListWorkflowBuildVersionsRequest | ListWorkflowBuildVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListWorkflowBuildVersionsResponse],
            error_mapper=list_workflow_build_versions_error_mapper,
            request_options=request_options,
        )

    def list_workflows(
        self,
        *,
        body: ListWorkflowsRequest | ListWorkflowsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkflowsResponse, ListWorkflowsErrorBody]:
        """Lists workflow versions based on filtering parameters. To list the build versions of a specific workflow
        version, call ListWorkflowBuildVersions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListWorkflows"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListWorkflowsRequest | ListWorkflowsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListWorkflowsResponse],
            error_mapper=list_workflows_error_mapper,
            request_options=request_options,
        )

    def retry_image(
        self,
        *,
        body: RetryImageRequest | RetryImageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RetryImageResponse, RetryImageErrorBody]:
        """Retries a failed or canceled image build without rebuilding the phases that already completed. The image
        re-runs asynchronously in place: the same build version returns to the test or distribution phase where it
        failed and continues from there. No new image build version is created. Retry is only supported for AMI-based
        images.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/RetryImage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RetryImageRequest | RetryImageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RetryImageResponse],
            error_mapper=retry_image_error_mapper,
            request_options=request_options,
        )

    def send_workflow_step_action(
        self,
        *,
        body: SendWorkflowStepActionRequest | SendWorkflowStepActionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SendWorkflowStepActionResponse, SendWorkflowStepActionErrorBody]:
        """Sends an action to a workflow step that has paused at a WaitForAction step, so that image creation can
        continue. To find the steps that are waiting for an action, call ListWaitingWorkflowSteps.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/SendWorkflowStepAction"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SendWorkflowStepActionRequest | SendWorkflowStepActionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SendWorkflowStepActionResponse],
            error_mapper=send_workflow_step_action_error_mapper,
            request_options=request_options,
        )

    def start_resource_state_update(
        self,
        *,
        body: StartResourceStateUpdateRequest | StartResourceStateUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartResourceStateUpdateResponse, StartResourceStateUpdateErrorBody]:
        """Begins an ad-hoc state change for the specified image build version. This is a one-time operation - if you
        schedule the update, it runs only once. If the request includes underlying resources, or schedules the update
        far enough in the future, Image Builder runs the update as an asynchronous lifecycle execution and returns its
        identifier. Otherwise, for target states other than DELETED, the state change applies immediately. If a request
        that starts a lifecycle execution arrives while the image already has one in progress, Image Builder rejects it.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/StartResourceStateUpdate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartResourceStateUpdateRequest | StartResourceStateUpdateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartResourceStateUpdateResponse],
            error_mapper=start_resource_state_update_error_mapper,
            request_options=request_options,
        )

    def update_lifecycle_policy(
        self,
        *,
        body: UpdateLifecyclePolicyRequest | UpdateLifecyclePolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateLifecyclePolicyResponse, UpdateLifecyclePolicyErrorBody]:
        """Updates the specified lifecycle policy. The request replaces the existing policy configuration rather than
        merging changes, so re-specify every setting that you want to keep. The resourceType must match the existing
        policy's value.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/UpdateLifecyclePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateLifecyclePolicyRequest | UpdateLifecyclePolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateLifecyclePolicyResponse],
            error_mapper=update_lifecycle_policy_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_lifecycle_execution(
        self,
        *,
        body: CancelLifecycleExecutionRequest | CancelLifecycleExecutionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CancelLifecycleExecutionResponse, CancelLifecycleExecutionErrorBody]:
        """Cancels a lifecycle execution – a single run of lifecycle actions that a lifecycle policy or a
        StartResourceStateUpdate request started. You can only cancel an execution that hasn't reached a terminal state.
        Cancellation is asynchronous and doesn't undo completed lifecycle actions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/CancelLifecycleExecution"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CancelLifecycleExecutionRequest | CancelLifecycleExecutionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CancelLifecycleExecutionResponse],
            error_mapper=cancel_lifecycle_execution_error_mapper,
            request_options=request_options,
        )

    async def create_lifecycle_policy(
        self,
        *,
        body: CreateLifecyclePolicyRequest | CreateLifecyclePolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateLifecyclePolicyResponse, CreateLifecyclePolicyErrorBody]:
        """Creates a lifecycle policy resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/CreateLifecyclePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateLifecyclePolicyRequest | CreateLifecyclePolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateLifecyclePolicyResponse],
            error_mapper=create_lifecycle_policy_error_mapper,
            request_options=request_options,
        )

    async def create_workflow(
        self,
        *,
        body: CreateWorkflowRequest | CreateWorkflowRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWorkflowResponse, CreateWorkflowErrorBody]:
        """Creates a new workflow or a new version of an existing workflow. If a workflow with the same name and
        semantic version already exists, and your request changes its configuration, Image Builder creates a new build
        version. If the configuration is identical to the latest build version, the request fails because that workflow
        configuration already exists.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/CreateWorkflow"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateWorkflowRequest | CreateWorkflowRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateWorkflowResponse],
            error_mapper=create_workflow_error_mapper,
            request_options=request_options,
        )

    async def delete_lifecycle_policy(
        self, lifecycle_policy_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteLifecyclePolicyResponse, DeleteLifecyclePolicyErrorBody]:
        """Deletes the specified lifecycle policy resource. Deleting the policy removes its schedule, so no further
        lifecycle runs occur for that policy. If a lifecycle execution is in progress for the policy, Image Builder
        cancels it. Deletion doesn't revert actions that the policy already applied to your resources.

        Args:
            lifecycle_policy_arn: The Amazon Resource Name (ARN) of the lifecycle policy resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/DeleteLifecyclePolicy"),
            query_params=[param[str]("lifecyclePolicyArn", lifecycle_policy_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteLifecyclePolicyResponse],
            error_mapper=delete_lifecycle_policy_error_mapper,
            request_options=request_options,
        )

    async def delete_workflow(
        self, workflow_build_version_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteWorkflowResponse, DeleteWorkflowErrorBody]:
        """Deletes a specific workflow resource. You can't delete a workflow build version while an image pipeline
        references it. The request fails with ResourceDependencyException.

        Args:
            workflow_build_version_arn: The Amazon Resource Name (ARN) of the workflow resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/DeleteWorkflow"),
            query_params=[param[str]("workflowBuildVersionArn", workflow_build_version_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteWorkflowResponse],
            error_mapper=delete_workflow_error_mapper,
            request_options=request_options,
        )

    async def distribute_image(
        self,
        *,
        body: DistributeImageRequest | DistributeImageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DistributeImageResponse, DistributeImageErrorBody]:
        """Distributes an existing AMI to target Regions and accounts without running the full image build process. This
        operation only runs the distribution phase on an image that has already been built.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/DistributeImage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DistributeImageRequest | DistributeImageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DistributeImageResponse],
            error_mapper=distribute_image_error_mapper,
            request_options=request_options,
        )

    async def get_lifecycle_execution(
        self, lifecycle_execution_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetLifecycleExecutionResponse, GetLifecycleExecutionErrorBody]:
        """Retrieves runtime information for a lifecycle execution – a single run of lifecycle actions that a lifecycle
        policy or a StartResourceStateUpdate request started.

        Args:
            lifecycle_execution_id: The unique identifier for a runtime instance of the lifecycle policy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetLifecycleExecution"),
            query_params=[param[str]("lifecycleExecutionId", lifecycle_execution_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetLifecycleExecutionResponse],
            error_mapper=get_lifecycle_execution_error_mapper,
            request_options=request_options,
        )

    async def get_lifecycle_policy(
        self, lifecycle_policy_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetLifecyclePolicyResponse, GetLifecyclePolicyErrorBody]:
        """Retrieves details for the specified image lifecycle policy.

        Args:
            lifecycle_policy_arn: Specifies the Amazon Resource Name (ARN) of the image lifecycle policy resource to
                get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetLifecyclePolicy"),
            query_params=[param[str]("lifecyclePolicyArn", lifecycle_policy_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetLifecyclePolicyResponse],
            error_mapper=get_lifecycle_policy_error_mapper,
            request_options=request_options,
        )

    async def get_marketplace_resource(
        self,
        *,
        body: GetMarketplaceResourceRequest | GetMarketplaceResourceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMarketplaceResourceResponse, GetMarketplaceResourceErrorBody]:
        """Verifies the subscription and performs resource dependency checks on the requested Amazon Web Services
        Marketplace resource. The caller must be entitled to the resource. For Amazon Web Services Marketplace
        components, the response contains fields to download the components and their artifacts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/GetMarketplaceResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetMarketplaceResourceRequest | GetMarketplaceResourceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMarketplaceResourceResponse],
            error_mapper=get_marketplace_resource_error_mapper,
            request_options=request_options,
        )

    async def get_workflow(
        self, workflow_build_version_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetWorkflowResponse, GetWorkflowErrorBody]:
        """Retrieves a workflow resource object.

        Args:
            workflow_build_version_arn: The Amazon Resource Name (ARN) of the workflow resource that you want to get.
                You can specify a build version ARN, or a version ARN with or without wildcards (x) in its version
                segments. Image Builder resolves version and wildcard ARNs to the most recent matching build version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetWorkflow"),
            query_params=[param[str]("workflowBuildVersionArn", workflow_build_version_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetWorkflowResponse],
            error_mapper=get_workflow_error_mapper,
            request_options=request_options,
        )

    async def import_disk_image(
        self,
        *,
        body: ImportDiskImageRequest | ImportDiskImageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ImportDiskImageResponse, ImportDiskImageErrorBody]:
        """Imports a Windows operating system image from a verified Microsoft ISO disk file. The following disk images
        are supported: Windows 11 Enterprise The response returns as soon as Image Builder creates the new image
        resource in the PENDING state. The conversion from ISO file to AMI then runs asynchronously on an EC2 instance
        that Image Builder launches with the specified infrastructure configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ImportDiskImage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ImportDiskImageRequest | ImportDiskImageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ImportDiskImageResponse],
            error_mapper=import_disk_image_error_mapper,
            request_options=request_options,
        )

    async def list_lifecycle_execution_resources(
        self,
        *,
        body: ListLifecycleExecutionResourcesRequest | ListLifecycleExecutionResourcesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLifecycleExecutionResourcesResponse, ListLifecycleExecutionResourcesErrorBody]:
        """Lists resources that the runtime instance of the image lifecycle identified for lifecycle actions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListLifecycleExecutionResources"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListLifecycleExecutionResourcesRequest | ListLifecycleExecutionResourcesRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListLifecycleExecutionResourcesResponse],
            error_mapper=list_lifecycle_execution_resources_error_mapper,
            request_options=request_options,
        )

    async def list_lifecycle_executions(
        self,
        *,
        body: ListLifecycleExecutionsRequest | ListLifecycleExecutionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLifecycleExecutionsResponse, ListLifecycleExecutionsErrorBody]:
        """Retrieves the lifecycle runtime history for the specified resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListLifecycleExecutions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListLifecycleExecutionsRequest | ListLifecycleExecutionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListLifecycleExecutionsResponse],
            error_mapper=list_lifecycle_executions_error_mapper,
            request_options=request_options,
        )

    async def list_lifecycle_policies(
        self,
        *,
        body: ListLifecyclePoliciesRequest | ListLifecyclePoliciesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLifecyclePoliciesResponse, ListLifecyclePoliciesErrorBody]:
        """Retrieves a list of lifecycle policies in your Amazon Web Services account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListLifecyclePolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListLifecyclePoliciesRequest | ListLifecyclePoliciesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListLifecyclePoliciesResponse],
            error_mapper=list_lifecycle_policies_error_mapper,
            request_options=request_options,
        )

    async def list_waiting_workflow_steps(
        self,
        *,
        body: ListWaitingWorkflowStepsRequest | ListWaitingWorkflowStepsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWaitingWorkflowStepsResponse, ListWaitingWorkflowStepsErrorBody]:
        """Lists the workflow steps in your Amazon Web Services account that have paused at a WaitForAction step, and
        are waiting for you to respond. To send a response, call SendWorkflowStepAction.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListWaitingWorkflowSteps"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListWaitingWorkflowStepsRequest | ListWaitingWorkflowStepsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListWaitingWorkflowStepsResponse],
            error_mapper=list_waiting_workflow_steps_error_mapper,
            request_options=request_options,
        )

    async def list_workflow_build_versions(
        self,
        *,
        body: ListWorkflowBuildVersionsRequest | ListWorkflowBuildVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkflowBuildVersionsResponse, ListWorkflowBuildVersionsErrorBody]:
        """Returns a list of build versions for a specific workflow resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListWorkflowBuildVersions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListWorkflowBuildVersionsRequest | ListWorkflowBuildVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListWorkflowBuildVersionsResponse],
            error_mapper=list_workflow_build_versions_error_mapper,
            request_options=request_options,
        )

    async def list_workflows(
        self,
        *,
        body: ListWorkflowsRequest | ListWorkflowsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkflowsResponse, ListWorkflowsErrorBody]:
        """Lists workflow versions based on filtering parameters. To list the build versions of a specific workflow
        version, call ListWorkflowBuildVersions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListWorkflows"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListWorkflowsRequest | ListWorkflowsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListWorkflowsResponse],
            error_mapper=list_workflows_error_mapper,
            request_options=request_options,
        )

    async def retry_image(
        self,
        *,
        body: RetryImageRequest | RetryImageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RetryImageResponse, RetryImageErrorBody]:
        """Retries a failed or canceled image build without rebuilding the phases that already completed. The image
        re-runs asynchronously in place: the same build version returns to the test or distribution phase where it
        failed and continues from there. No new image build version is created. Retry is only supported for AMI-based
        images.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/RetryImage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RetryImageRequest | RetryImageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RetryImageResponse],
            error_mapper=retry_image_error_mapper,
            request_options=request_options,
        )

    async def send_workflow_step_action(
        self,
        *,
        body: SendWorkflowStepActionRequest | SendWorkflowStepActionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SendWorkflowStepActionResponse, SendWorkflowStepActionErrorBody]:
        """Sends an action to a workflow step that has paused at a WaitForAction step, so that image creation can
        continue. To find the steps that are waiting for an action, call ListWaitingWorkflowSteps.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/SendWorkflowStepAction"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SendWorkflowStepActionRequest | SendWorkflowStepActionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SendWorkflowStepActionResponse],
            error_mapper=send_workflow_step_action_error_mapper,
            request_options=request_options,
        )

    async def start_resource_state_update(
        self,
        *,
        body: StartResourceStateUpdateRequest | StartResourceStateUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartResourceStateUpdateResponse, StartResourceStateUpdateErrorBody]:
        """Begins an ad-hoc state change for the specified image build version. This is a one-time operation - if you
        schedule the update, it runs only once. If the request includes underlying resources, or schedules the update
        far enough in the future, Image Builder runs the update as an asynchronous lifecycle execution and returns its
        identifier. Otherwise, for target states other than DELETED, the state change applies immediately. If a request
        that starts a lifecycle execution arrives while the image already has one in progress, Image Builder rejects it.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/StartResourceStateUpdate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartResourceStateUpdateRequest | StartResourceStateUpdateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartResourceStateUpdateResponse],
            error_mapper=start_resource_state_update_error_mapper,
            request_options=request_options,
        )

    async def update_lifecycle_policy(
        self,
        *,
        body: UpdateLifecyclePolicyRequest | UpdateLifecyclePolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateLifecyclePolicyResponse, UpdateLifecyclePolicyErrorBody]:
        """Updates the specified lifecycle policy. The request replaces the existing policy configuration rather than
        merging changes, so re-specify every setting that you want to keep. The resourceType must match the existing
        policy's value.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/UpdateLifecyclePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateLifecyclePolicyRequest | UpdateLifecyclePolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateLifecyclePolicyResponse],
            error_mapper=update_lifecycle_policy_error_mapper,
            request_options=request_options,
        )

from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_workflow_step_execution_error import (
    GetWorkflowStepExecutionErrorBody,
    get_workflow_step_execution_error_mapper,
)
from ..models.get_workflow_step_execution_response import GetWorkflowStepExecutionResponse
from ..server.server import Server


class Getworkflowstepexecution:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GetworkflowstepexecutionWithRawResponse(client, server, auth)

    def get_workflow_step_execution(
        self, step_execution_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetWorkflowStepExecutionResponse:
        """Retrieves runtime information for a specific runtime instance of the workflow step.

        Args:
            step_execution_id: The unique identifier for the runtime instance of the workflow step that you want to get
                runtime details for. To get the identifiers for the steps that ran in a workflow, call
                ListWorkflowStepExecutions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.get_workflow_step_execution(step_execution_id, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> GetworkflowstepexecutionWithRawResponse:
        return self._with_raw_response


class AsyncGetworkflowstepexecution:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGetworkflowstepexecutionWithRawResponse(client, server, auth)

    async def get_workflow_step_execution(
        self, step_execution_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetWorkflowStepExecutionResponse:
        """Retrieves runtime information for a specific runtime instance of the workflow step.

        Args:
            step_execution_id: The unique identifier for the runtime instance of the workflow step that you want to get
                runtime details for. To get the identifiers for the steps that ran in a workflow, call
                ListWorkflowStepExecutions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_workflow_step_execution(
                step_execution_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncGetworkflowstepexecutionWithRawResponse:
        return self._with_raw_response


class GetworkflowstepexecutionWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_workflow_step_execution(
        self, step_execution_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetWorkflowStepExecutionResponse, GetWorkflowStepExecutionErrorBody]:
        """Retrieves runtime information for a specific runtime instance of the workflow step.

        Args:
            step_execution_id: The unique identifier for the runtime instance of the workflow step that you want to get
                runtime details for. To get the identifiers for the steps that ran in a workflow, call
                ListWorkflowStepExecutions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetWorkflowStepExecution"),
            query_params=[param[str]("stepExecutionId", step_execution_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetWorkflowStepExecutionResponse],
            error_mapper=get_workflow_step_execution_error_mapper,
            request_options=request_options,
        )


class AsyncGetworkflowstepexecutionWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_workflow_step_execution(
        self, step_execution_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetWorkflowStepExecutionResponse, GetWorkflowStepExecutionErrorBody]:
        """Retrieves runtime information for a specific runtime instance of the workflow step.

        Args:
            step_execution_id: The unique identifier for the runtime instance of the workflow step that you want to get
                runtime details for. To get the identifiers for the steps that ran in a workflow, call
                ListWorkflowStepExecutions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetWorkflowStepExecution"),
            query_params=[param[str]("stepExecutionId", step_execution_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetWorkflowStepExecutionResponse],
            error_mapper=get_workflow_step_execution_error_mapper,
            request_options=request_options,
        )

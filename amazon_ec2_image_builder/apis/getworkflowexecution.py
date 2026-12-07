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
from ..errors.get_workflow_execution_error import GetWorkflowExecutionErrorBody, get_workflow_execution_error_mapper
from ..models.get_workflow_execution_response import GetWorkflowExecutionResponse
from ..server.server import Server


class Getworkflowexecution:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GetworkflowexecutionWithRawResponse(client, server, auth)

    def get_workflow_execution(
        self, workflow_execution_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetWorkflowExecutionResponse:
        """Retrieves runtime information for a specific runtime instance of the workflow.

        Args:
            workflow_execution_id: Use the unique identifier for a runtime instance of the workflow to get runtime
                details.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.get_workflow_execution(workflow_execution_id, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> GetworkflowexecutionWithRawResponse:
        return self._with_raw_response


class AsyncGetworkflowexecution:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGetworkflowexecutionWithRawResponse(client, server, auth)

    async def get_workflow_execution(
        self, workflow_execution_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetWorkflowExecutionResponse:
        """Retrieves runtime information for a specific runtime instance of the workflow.

        Args:
            workflow_execution_id: Use the unique identifier for a runtime instance of the workflow to get runtime
                details.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_workflow_execution(workflow_execution_id, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncGetworkflowexecutionWithRawResponse:
        return self._with_raw_response


class GetworkflowexecutionWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_workflow_execution(
        self, workflow_execution_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetWorkflowExecutionResponse, GetWorkflowExecutionErrorBody]:
        """Retrieves runtime information for a specific runtime instance of the workflow.

        Args:
            workflow_execution_id: Use the unique identifier for a runtime instance of the workflow to get runtime
                details.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetWorkflowExecution"),
            query_params=[param[str]("workflowExecutionId", workflow_execution_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetWorkflowExecutionResponse],
            error_mapper=get_workflow_execution_error_mapper,
            request_options=request_options,
        )


class AsyncGetworkflowexecutionWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_workflow_execution(
        self, workflow_execution_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetWorkflowExecutionResponse, GetWorkflowExecutionErrorBody]:
        """Retrieves runtime information for a specific runtime instance of the workflow.

        Args:
            workflow_execution_id: Use the unique identifier for a runtime instance of the workflow to get runtime
                details.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetWorkflowExecution"),
            query_params=[param[str]("workflowExecutionId", workflow_execution_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetWorkflowExecutionResponse],
            error_mapper=get_workflow_execution_error_mapper,
            request_options=request_options,
        )

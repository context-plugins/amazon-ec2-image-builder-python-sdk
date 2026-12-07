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
from ..errors.list_workflow_step_executions_error import (
    ListWorkflowStepExecutionsErrorBody,
    list_workflow_step_executions_error_mapper,
)
from ..models.list_workflow_step_executions_request import (
    ListWorkflowStepExecutionsRequest,
    ListWorkflowStepExecutionsRequestDict,
)
from ..models.list_workflow_step_executions_response import ListWorkflowStepExecutionsResponse
from ..server.server import Server


class Listworkflowstepexecutions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListworkflowstepexecutionsWithRawResponse(client, server, auth)

    def list_workflow_step_executions(
        self,
        *,
        body: ListWorkflowStepExecutionsRequest | ListWorkflowStepExecutionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListWorkflowStepExecutionsResponse:
        """Returns runtime data for each step in a runtime instance of the workflow that you specify in the request.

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
        return unwrap(self._with_raw_response.list_workflow_step_executions(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ListworkflowstepexecutionsWithRawResponse:
        return self._with_raw_response


class AsyncListworkflowstepexecutions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListworkflowstepexecutionsWithRawResponse(client, server, auth)

    async def list_workflow_step_executions(
        self,
        *,
        body: ListWorkflowStepExecutionsRequest | ListWorkflowStepExecutionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListWorkflowStepExecutionsResponse:
        """Returns runtime data for each step in a runtime instance of the workflow that you specify in the request.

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
            await self._with_raw_response.list_workflow_step_executions(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncListworkflowstepexecutionsWithRawResponse:
        return self._with_raw_response


class ListworkflowstepexecutionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_workflow_step_executions(
        self,
        *,
        body: ListWorkflowStepExecutionsRequest | ListWorkflowStepExecutionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkflowStepExecutionsResponse, ListWorkflowStepExecutionsErrorBody]:
        """Returns runtime data for each step in a runtime instance of the workflow that you specify in the request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListWorkflowStepExecutions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListWorkflowStepExecutionsRequest | ListWorkflowStepExecutionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListWorkflowStepExecutionsResponse],
            error_mapper=list_workflow_step_executions_error_mapper,
            request_options=request_options,
        )


class AsyncListworkflowstepexecutionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_workflow_step_executions(
        self,
        *,
        body: ListWorkflowStepExecutionsRequest | ListWorkflowStepExecutionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkflowStepExecutionsResponse, ListWorkflowStepExecutionsErrorBody]:
        """Returns runtime data for each step in a runtime instance of the workflow that you specify in the request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListWorkflowStepExecutions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListWorkflowStepExecutionsRequest | ListWorkflowStepExecutionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListWorkflowStepExecutionsResponse],
            error_mapper=list_workflow_step_executions_error_mapper,
            request_options=request_options,
        )

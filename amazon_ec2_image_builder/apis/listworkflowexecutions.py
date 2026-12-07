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
from ..errors.list_workflow_executions_error import (
    ListWorkflowExecutionsErrorBody,
    list_workflow_executions_error_mapper,
)
from ..models.list_workflow_executions_request import ListWorkflowExecutionsRequest, ListWorkflowExecutionsRequestDict
from ..models.list_workflow_executions_response import ListWorkflowExecutionsResponse
from ..server.server import Server


class Listworkflowexecutions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListworkflowexecutionsWithRawResponse(client, server, auth)

    def list_workflow_executions(
        self,
        *,
        body: ListWorkflowExecutionsRequest | ListWorkflowExecutionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListWorkflowExecutionsResponse:
        """Returns a list of workflow runtime instance metadata objects for a specific image build version.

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
        return unwrap(self._with_raw_response.list_workflow_executions(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ListworkflowexecutionsWithRawResponse:
        return self._with_raw_response


class AsyncListworkflowexecutions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListworkflowexecutionsWithRawResponse(client, server, auth)

    async def list_workflow_executions(
        self,
        *,
        body: ListWorkflowExecutionsRequest | ListWorkflowExecutionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListWorkflowExecutionsResponse:
        """Returns a list of workflow runtime instance metadata objects for a specific image build version.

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
            await self._with_raw_response.list_workflow_executions(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncListworkflowexecutionsWithRawResponse:
        return self._with_raw_response


class ListworkflowexecutionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_workflow_executions(
        self,
        *,
        body: ListWorkflowExecutionsRequest | ListWorkflowExecutionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkflowExecutionsResponse, ListWorkflowExecutionsErrorBody]:
        """Returns a list of workflow runtime instance metadata objects for a specific image build version.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListWorkflowExecutions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListWorkflowExecutionsRequest | ListWorkflowExecutionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListWorkflowExecutionsResponse],
            error_mapper=list_workflow_executions_error_mapper,
            request_options=request_options,
        )


class AsyncListworkflowexecutionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_workflow_executions(
        self,
        *,
        body: ListWorkflowExecutionsRequest | ListWorkflowExecutionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkflowExecutionsResponse, ListWorkflowExecutionsErrorBody]:
        """Returns a list of workflow runtime instance metadata objects for a specific image build version.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListWorkflowExecutions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListWorkflowExecutionsRequest | ListWorkflowExecutionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListWorkflowExecutionsResponse],
            error_mapper=list_workflow_executions_error_mapper,
            request_options=request_options,
        )

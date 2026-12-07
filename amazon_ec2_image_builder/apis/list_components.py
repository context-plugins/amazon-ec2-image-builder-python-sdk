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
from ..errors.list_components_error import ListComponentsErrorBody, list_components_error_mapper
from ..models.list_components_request import ListComponentsRequest, ListComponentsRequestDict
from ..models.list_components_response import ListComponentsResponse
from ..server.server import Server


class ListComponents:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListComponentsWithRawResponse(client, server, auth)

    def list_components(
        self,
        *,
        body: ListComponentsRequest | ListComponentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListComponentsResponse:
        """Returns the list of components that you have access to. By default, the response doesn't include components
        in the DEPRECATED state. To list deprecated components, use the status filter with the value DEPRECATED. The
        semantic version has four nodes: ../. You can assign values for the first three, and can filter on all of them.
        Filtering: You can use wildcards (x) to specify the most recent versions or nodes when selecting the base image
        or components for your recipe. When you use a wildcard in any node, all nodes to the right of the first wildcard
        must also be wildcards.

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
        return unwrap(self._with_raw_response.list_components(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ListComponentsWithRawResponse:
        return self._with_raw_response


class AsyncListComponents:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListComponentsWithRawResponse(client, server, auth)

    async def list_components(
        self,
        *,
        body: ListComponentsRequest | ListComponentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListComponentsResponse:
        """Returns the list of components that you have access to. By default, the response doesn't include components
        in the DEPRECATED state. To list deprecated components, use the status filter with the value DEPRECATED. The
        semantic version has four nodes: ../. You can assign values for the first three, and can filter on all of them.
        Filtering: You can use wildcards (x) to specify the most recent versions or nodes when selecting the base image
        or components for your recipe. When you use a wildcard in any node, all nodes to the right of the first wildcard
        must also be wildcards.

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
        return unwrap(await self._with_raw_response.list_components(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncListComponentsWithRawResponse:
        return self._with_raw_response


class ListComponentsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_components(
        self,
        *,
        body: ListComponentsRequest | ListComponentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListComponentsResponse, ListComponentsErrorBody]:
        """Returns the list of components that you have access to. By default, the response doesn't include components
        in the DEPRECATED state. To list deprecated components, use the status filter with the value DEPRECATED. The
        semantic version has four nodes: ../. You can assign values for the first three, and can filter on all of them.
        Filtering: You can use wildcards (x) to specify the most recent versions or nodes when selecting the base image
        or components for your recipe. When you use a wildcard in any node, all nodes to the right of the first wildcard
        must also be wildcards.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListComponents"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListComponentsRequest | ListComponentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListComponentsResponse],
            error_mapper=list_components_error_mapper,
            request_options=request_options,
        )


class AsyncListComponentsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_components(
        self,
        *,
        body: ListComponentsRequest | ListComponentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListComponentsResponse, ListComponentsErrorBody]:
        """Returns the list of components that you have access to. By default, the response doesn't include components
        in the DEPRECATED state. To list deprecated components, use the status filter with the value DEPRECATED. The
        semantic version has four nodes: ../. You can assign values for the first three, and can filter on all of them.
        Filtering: You can use wildcards (x) to specify the most recent versions or nodes when selecting the base image
        or components for your recipe. When you use a wildcard in any node, all nodes to the right of the first wildcard
        must also be wildcards.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListComponents"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListComponentsRequest | ListComponentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListComponentsResponse],
            error_mapper=list_components_error_mapper,
            request_options=request_options,
        )

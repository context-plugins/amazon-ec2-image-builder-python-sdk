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
from ..errors.list_component_build_versions_error import (
    ListComponentBuildVersionsErrorBody,
    list_component_build_versions_error_mapper,
)
from ..models.list_component_build_versions_request import (
    ListComponentBuildVersionsRequest,
    ListComponentBuildVersionsRequestDict,
)
from ..models.list_component_build_versions_response import ListComponentBuildVersionsResponse
from ..server.server import Server


class Listcomponentbuildversions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListcomponentbuildversionsWithRawResponse(client, server, auth)

    def list_component_build_versions(
        self,
        *,
        body: ListComponentBuildVersionsRequest | ListComponentBuildVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListComponentBuildVersionsResponse:
        """Returns a list of component build versions for the specified component version ARN. You can only list build
        versions for components that your account owns. Deprecated build versions aren't included in the results.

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
        return unwrap(self._with_raw_response.list_component_build_versions(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ListcomponentbuildversionsWithRawResponse:
        return self._with_raw_response


class AsyncListcomponentbuildversions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListcomponentbuildversionsWithRawResponse(client, server, auth)

    async def list_component_build_versions(
        self,
        *,
        body: ListComponentBuildVersionsRequest | ListComponentBuildVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListComponentBuildVersionsResponse:
        """Returns a list of component build versions for the specified component version ARN. You can only list build
        versions for components that your account owns. Deprecated build versions aren't included in the results.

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
            await self._with_raw_response.list_component_build_versions(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncListcomponentbuildversionsWithRawResponse:
        return self._with_raw_response


class ListcomponentbuildversionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_component_build_versions(
        self,
        *,
        body: ListComponentBuildVersionsRequest | ListComponentBuildVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListComponentBuildVersionsResponse, ListComponentBuildVersionsErrorBody]:
        """Returns a list of component build versions for the specified component version ARN. You can only list build
        versions for components that your account owns. Deprecated build versions aren't included in the results.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListComponentBuildVersions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListComponentBuildVersionsRequest | ListComponentBuildVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListComponentBuildVersionsResponse],
            error_mapper=list_component_build_versions_error_mapper,
            request_options=request_options,
        )


class AsyncListcomponentbuildversionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_component_build_versions(
        self,
        *,
        body: ListComponentBuildVersionsRequest | ListComponentBuildVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListComponentBuildVersionsResponse, ListComponentBuildVersionsErrorBody]:
        """Returns a list of component build versions for the specified component version ARN. You can only list build
        versions for components that your account owns. Deprecated build versions aren't included in the results.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListComponentBuildVersions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListComponentBuildVersionsRequest | ListComponentBuildVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListComponentBuildVersionsResponse],
            error_mapper=list_component_build_versions_error_mapper,
            request_options=request_options,
        )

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
from ..errors.list_image_build_versions_error import (
    ListImageBuildVersionsErrorBody,
    list_image_build_versions_error_mapper,
)
from ..models.list_image_build_versions_request import ListImageBuildVersionsRequest, ListImageBuildVersionsRequestDict
from ..models.list_image_build_versions_response import ListImageBuildVersionsResponse
from ..server.server import Server


class Listimagebuildversions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListimagebuildversionsWithRawResponse(client, server, auth)

    def list_image_build_versions(
        self,
        *,
        body: ListImageBuildVersionsRequest | ListImageBuildVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListImageBuildVersionsResponse:
        """Returns a list of image build versions.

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
        return unwrap(self._with_raw_response.list_image_build_versions(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ListimagebuildversionsWithRawResponse:
        return self._with_raw_response


class AsyncListimagebuildversions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListimagebuildversionsWithRawResponse(client, server, auth)

    async def list_image_build_versions(
        self,
        *,
        body: ListImageBuildVersionsRequest | ListImageBuildVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListImageBuildVersionsResponse:
        """Returns a list of image build versions.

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
            await self._with_raw_response.list_image_build_versions(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncListimagebuildversionsWithRawResponse:
        return self._with_raw_response


class ListimagebuildversionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_image_build_versions(
        self,
        *,
        body: ListImageBuildVersionsRequest | ListImageBuildVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListImageBuildVersionsResponse, ListImageBuildVersionsErrorBody]:
        """Returns a list of image build versions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListImageBuildVersions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListImageBuildVersionsRequest | ListImageBuildVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListImageBuildVersionsResponse],
            error_mapper=list_image_build_versions_error_mapper,
            request_options=request_options,
        )


class AsyncListimagebuildversionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_image_build_versions(
        self,
        *,
        body: ListImageBuildVersionsRequest | ListImageBuildVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListImageBuildVersionsResponse, ListImageBuildVersionsErrorBody]:
        """Returns a list of image build versions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListImageBuildVersions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListImageBuildVersionsRequest | ListImageBuildVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListImageBuildVersionsResponse],
            error_mapper=list_image_build_versions_error_mapper,
            request_options=request_options,
        )

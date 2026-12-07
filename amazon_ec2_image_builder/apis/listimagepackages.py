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
from ..errors.list_image_packages_error import ListImagePackagesErrorBody, list_image_packages_error_mapper
from ..models.list_image_packages_request import ListImagePackagesRequest, ListImagePackagesRequestDict
from ..models.list_image_packages_response import ListImagePackagesResponse
from ..server.server import Server


class Listimagepackages:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListimagepackagesWithRawResponse(client, server, auth)

    def list_image_packages(
        self,
        *,
        body: ListImagePackagesRequest | ListImagePackagesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListImagePackagesResponse:
        """Lists the packages that are associated with an image build version, as determined by Amazon Web Services
        Systems Manager Inventory at build time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidPaginationTokenException;
                InvalidRequestException ForbiddenException ResourceNotFoundException ServiceException
                ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                ResourceNotFoundException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.list_image_packages(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ListimagepackagesWithRawResponse:
        return self._with_raw_response


class AsyncListimagepackages:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListimagepackagesWithRawResponse(client, server, auth)

    async def list_image_packages(
        self,
        *,
        body: ListImagePackagesRequest | ListImagePackagesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListImagePackagesResponse:
        """Lists the packages that are associated with an image build version, as determined by Amazon Web Services
        Systems Manager Inventory at build time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidPaginationTokenException;
                InvalidRequestException ForbiddenException ResourceNotFoundException ServiceException
                ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                ResourceNotFoundException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.list_image_packages(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncListimagepackagesWithRawResponse:
        return self._with_raw_response


class ListimagepackagesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_image_packages(
        self,
        *,
        body: ListImagePackagesRequest | ListImagePackagesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListImagePackagesResponse, ListImagePackagesErrorBody]:
        """Lists the packages that are associated with an image build version, as determined by Amazon Web Services
        Systems Manager Inventory at build time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListImagePackages"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListImagePackagesRequest | ListImagePackagesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListImagePackagesResponse],
            error_mapper=list_image_packages_error_mapper,
            request_options=request_options,
        )


class AsyncListimagepackagesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_image_packages(
        self,
        *,
        body: ListImagePackagesRequest | ListImagePackagesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListImagePackagesResponse, ListImagePackagesErrorBody]:
        """Lists the packages that are associated with an image build version, as determined by Amazon Web Services
        Systems Manager Inventory at build time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListImagePackages"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListImagePackagesRequest | ListImagePackagesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListImagePackagesResponse],
            error_mapper=list_image_packages_error_mapper,
            request_options=request_options,
        )

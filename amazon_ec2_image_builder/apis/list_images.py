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
from ..errors.list_images_error import ListImagesErrorBody, list_images_error_mapper
from ..models.list_images_request import ListImagesRequest, ListImagesRequestDict
from ..models.list_images_response import ListImagesResponse
from ..server.server import Server


class ListImages:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListImagesWithRawResponse(client, server, auth)

    def list_images(
        self,
        *,
        body: ListImagesRequest | ListImagesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListImagesResponse:
        """Returns the list of images that you have access to.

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
        return unwrap(self._with_raw_response.list_images(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ListImagesWithRawResponse:
        return self._with_raw_response


class AsyncListImages:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListImagesWithRawResponse(client, server, auth)

    async def list_images(
        self,
        *,
        body: ListImagesRequest | ListImagesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListImagesResponse:
        """Returns the list of images that you have access to.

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
        return unwrap(await self._with_raw_response.list_images(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncListImagesWithRawResponse:
        return self._with_raw_response


class ListImagesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_images(
        self,
        *,
        body: ListImagesRequest | ListImagesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListImagesResponse, ListImagesErrorBody]:
        """Returns the list of images that you have access to.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListImages"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListImagesRequest | ListImagesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListImagesResponse],
            error_mapper=list_images_error_mapper,
            request_options=request_options,
        )


class AsyncListImagesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_images(
        self,
        *,
        body: ListImagesRequest | ListImagesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListImagesResponse, ListImagesErrorBody]:
        """Returns the list of images that you have access to.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListImages"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListImagesRequest | ListImagesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListImagesResponse],
            error_mapper=list_images_error_mapper,
            request_options=request_options,
        )

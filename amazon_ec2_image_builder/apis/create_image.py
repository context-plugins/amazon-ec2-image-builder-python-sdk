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
from ..errors.create_image_error import CreateImageErrorBody, create_image_error_mapper
from ..models.create_image_request import CreateImageRequest, CreateImageRequestDict
from ..models.create_image_response import CreateImageResponse
from ..server.server import Server


class CreateImage:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CreateImageWithRawResponse(client, server, auth)

    def create_image(
        self,
        *,
        body: CreateImageRequest | CreateImageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateImageResponse:
        """Creates a new image along with all configured output resources defined in the distribution configuration. You
        must specify exactly one recipe for your image, using either a containerRecipeArn or an imageRecipeArn. The
        response returns as soon as Image Builder creates the new image resource. The image build process runs
        asynchronously. To check its progress, call GetImage and check the image status.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidRequestException; ResourceInUseException ForbiddenException ServiceException
                ServiceQuotaExceededException ServiceUnavailableException ``error`` is ``ClientException |
                ServiceQuotaExceededException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.create_image(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> CreateImageWithRawResponse:
        return self._with_raw_response


class AsyncCreateImage:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCreateImageWithRawResponse(client, server, auth)

    async def create_image(
        self,
        *,
        body: CreateImageRequest | CreateImageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateImageResponse:
        """Creates a new image along with all configured output resources defined in the distribution configuration. You
        must specify exactly one recipe for your image, using either a containerRecipeArn or an imageRecipeArn. The
        response returns as soon as Image Builder creates the new image resource. The image build process runs
        asynchronously. To check its progress, call GetImage and check the image status.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidRequestException; ResourceInUseException ForbiddenException ServiceException
                ServiceQuotaExceededException ServiceUnavailableException ``error`` is ``ClientException |
                ServiceQuotaExceededException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.create_image(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCreateImageWithRawResponse:
        return self._with_raw_response


class CreateImageWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_image(
        self,
        *,
        body: CreateImageRequest | CreateImageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateImageResponse, CreateImageErrorBody]:
        """Creates a new image along with all configured output resources defined in the distribution configuration. You
        must specify exactly one recipe for your image, using either a containerRecipeArn or an imageRecipeArn. The
        response returns as soon as Image Builder creates the new image resource. The image build process runs
        asynchronously. To check its progress, call GetImage and check the image status.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/CreateImage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateImageRequest | CreateImageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateImageResponse],
            error_mapper=create_image_error_mapper,
            request_options=request_options,
        )


class AsyncCreateImageWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_image(
        self,
        *,
        body: CreateImageRequest | CreateImageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateImageResponse, CreateImageErrorBody]:
        """Creates a new image along with all configured output resources defined in the distribution configuration. You
        must specify exactly one recipe for your image, using either a containerRecipeArn or an imageRecipeArn. The
        response returns as soon as Image Builder creates the new image resource. The image build process runs
        asynchronously. To check its progress, call GetImage and check the image status.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/CreateImage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateImageRequest | CreateImageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateImageResponse],
            error_mapper=create_image_error_mapper,
            request_options=request_options,
        )

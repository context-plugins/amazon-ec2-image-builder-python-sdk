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
from ..errors.cancel_image_creation_error import CancelImageCreationErrorBody, cancel_image_creation_error_mapper
from ..models.cancel_image_creation_request import CancelImageCreationRequest, CancelImageCreationRequestDict
from ..models.cancel_image_creation_response import CancelImageCreationResponse
from ..server.server import Server


class Cancelimagecreation:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CancelimagecreationWithRawResponse(client, server, auth)

    def cancel_image_creation(
        self,
        *,
        body: CancelImageCreationRequest | CancelImageCreationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CancelImageCreationResponse:
        """Cancels the creation of an image. This operation can only be used on images in a non-terminal state.
        Cancellation is asynchronous: the request returns immediately, then Image Builder stops the running build and
        moves the image to the CANCELLED state. Output resources that the build already created, such as AMIs and
        snapshots, aren't removed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidRequestException; ResourceInUseException ForbiddenException ServiceException
                ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.cancel_image_creation(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> CancelimagecreationWithRawResponse:
        return self._with_raw_response


class AsyncCancelimagecreation:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCancelimagecreationWithRawResponse(client, server, auth)

    async def cancel_image_creation(
        self,
        *,
        body: CancelImageCreationRequest | CancelImageCreationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CancelImageCreationResponse:
        """Cancels the creation of an image. This operation can only be used on images in a non-terminal state.
        Cancellation is asynchronous: the request returns immediately, then Image Builder stops the running build and
        moves the image to the CANCELLED state. Output resources that the build already created, such as AMIs and
        snapshots, aren't removed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidRequestException; ResourceInUseException ForbiddenException ServiceException
                ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.cancel_image_creation(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCancelimagecreationWithRawResponse:
        return self._with_raw_response


class CancelimagecreationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_image_creation(
        self,
        *,
        body: CancelImageCreationRequest | CancelImageCreationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CancelImageCreationResponse, CancelImageCreationErrorBody]:
        """Cancels the creation of an image. This operation can only be used on images in a non-terminal state.
        Cancellation is asynchronous: the request returns immediately, then Image Builder stops the running build and
        moves the image to the CANCELLED state. Output resources that the build already created, such as AMIs and
        snapshots, aren't removed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/CancelImageCreation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CancelImageCreationRequest | CancelImageCreationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CancelImageCreationResponse],
            error_mapper=cancel_image_creation_error_mapper,
            request_options=request_options,
        )


class AsyncCancelimagecreationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_image_creation(
        self,
        *,
        body: CancelImageCreationRequest | CancelImageCreationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CancelImageCreationResponse, CancelImageCreationErrorBody]:
        """Cancels the creation of an image. This operation can only be used on images in a non-terminal state.
        Cancellation is asynchronous: the request returns immediately, then Image Builder stops the running build and
        moves the image to the CANCELLED state. Output resources that the build already created, such as AMIs and
        snapshots, aren't removed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/CancelImageCreation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CancelImageCreationRequest | CancelImageCreationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CancelImageCreationResponse],
            error_mapper=cancel_image_creation_error_mapper,
            request_options=request_options,
        )

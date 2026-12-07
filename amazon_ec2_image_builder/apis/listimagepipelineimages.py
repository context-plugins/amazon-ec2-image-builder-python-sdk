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
from ..errors.list_image_pipeline_images_error import (
    ListImagePipelineImagesErrorBody,
    list_image_pipeline_images_error_mapper,
)
from ..models.list_image_pipeline_images_request import (
    ListImagePipelineImagesRequest,
    ListImagePipelineImagesRequestDict,
)
from ..models.list_image_pipeline_images_response import ListImagePipelineImagesResponse
from ..server.server import Server


class Listimagepipelineimages:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListimagepipelineimagesWithRawResponse(client, server, auth)

    def list_image_pipeline_images(
        self,
        *,
        body: ListImagePipelineImagesRequest | ListImagePipelineImagesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListImagePipelineImagesResponse:
        """Returns a list of images created by the specified pipeline.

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
        return unwrap(self._with_raw_response.list_image_pipeline_images(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ListimagepipelineimagesWithRawResponse:
        return self._with_raw_response


class AsyncListimagepipelineimages:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListimagepipelineimagesWithRawResponse(client, server, auth)

    async def list_image_pipeline_images(
        self,
        *,
        body: ListImagePipelineImagesRequest | ListImagePipelineImagesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListImagePipelineImagesResponse:
        """Returns a list of images created by the specified pipeline.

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
        return unwrap(
            await self._with_raw_response.list_image_pipeline_images(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncListimagepipelineimagesWithRawResponse:
        return self._with_raw_response


class ListimagepipelineimagesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_image_pipeline_images(
        self,
        *,
        body: ListImagePipelineImagesRequest | ListImagePipelineImagesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListImagePipelineImagesResponse, ListImagePipelineImagesErrorBody]:
        """Returns a list of images created by the specified pipeline.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListImagePipelineImages"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListImagePipelineImagesRequest | ListImagePipelineImagesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListImagePipelineImagesResponse],
            error_mapper=list_image_pipeline_images_error_mapper,
            request_options=request_options,
        )


class AsyncListimagepipelineimagesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_image_pipeline_images(
        self,
        *,
        body: ListImagePipelineImagesRequest | ListImagePipelineImagesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListImagePipelineImagesResponse, ListImagePipelineImagesErrorBody]:
        """Returns a list of images created by the specified pipeline.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListImagePipelineImages"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListImagePipelineImagesRequest | ListImagePipelineImagesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListImagePipelineImagesResponse],
            error_mapper=list_image_pipeline_images_error_mapper,
            request_options=request_options,
        )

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
from ..errors.list_image_pipelines_error import ListImagePipelinesErrorBody, list_image_pipelines_error_mapper
from ..models.list_image_pipelines_request import ListImagePipelinesRequest, ListImagePipelinesRequestDict
from ..models.list_image_pipelines_response import ListImagePipelinesResponse
from ..server.server import Server


class Listimagepipelines:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListimagepipelinesWithRawResponse(client, server, auth)

    def list_image_pipelines(
        self,
        *,
        body: ListImagePipelinesRequest | ListImagePipelinesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListImagePipelinesResponse:
        """Returns a list of image pipelines.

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
        return unwrap(self._with_raw_response.list_image_pipelines(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ListimagepipelinesWithRawResponse:
        return self._with_raw_response


class AsyncListimagepipelines:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListimagepipelinesWithRawResponse(client, server, auth)

    async def list_image_pipelines(
        self,
        *,
        body: ListImagePipelinesRequest | ListImagePipelinesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListImagePipelinesResponse:
        """Returns a list of image pipelines.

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
        return unwrap(await self._with_raw_response.list_image_pipelines(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncListimagepipelinesWithRawResponse:
        return self._with_raw_response


class ListimagepipelinesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_image_pipelines(
        self,
        *,
        body: ListImagePipelinesRequest | ListImagePipelinesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListImagePipelinesResponse, ListImagePipelinesErrorBody]:
        """Returns a list of image pipelines.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListImagePipelines"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListImagePipelinesRequest | ListImagePipelinesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListImagePipelinesResponse],
            error_mapper=list_image_pipelines_error_mapper,
            request_options=request_options,
        )


class AsyncListimagepipelinesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_image_pipelines(
        self,
        *,
        body: ListImagePipelinesRequest | ListImagePipelinesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListImagePipelinesResponse, ListImagePipelinesErrorBody]:
        """Returns a list of image pipelines.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListImagePipelines"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListImagePipelinesRequest | ListImagePipelinesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListImagePipelinesResponse],
            error_mapper=list_image_pipelines_error_mapper,
            request_options=request_options,
        )

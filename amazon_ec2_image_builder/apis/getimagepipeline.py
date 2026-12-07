from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_image_pipeline_error import GetImagePipelineErrorBody, get_image_pipeline_error_mapper
from ..models.get_image_pipeline_response import GetImagePipelineResponse
from ..server.server import Server


class Getimagepipeline:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GetimagepipelineWithRawResponse(client, server, auth)

    def get_image_pipeline(
        self, image_pipeline_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetImagePipelineResponse:
        """Retrieves an image pipeline.

        Args:
            image_pipeline_arn: The Amazon Resource Name (ARN) of the image pipeline that you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.get_image_pipeline(image_pipeline_arn, request_options=request_options))

    @property
    def with_raw_response(self) -> GetimagepipelineWithRawResponse:
        return self._with_raw_response


class AsyncGetimagepipeline:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGetimagepipelineWithRawResponse(client, server, auth)

    async def get_image_pipeline(
        self, image_pipeline_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetImagePipelineResponse:
        """Retrieves an image pipeline.

        Args:
            image_pipeline_arn: The Amazon Resource Name (ARN) of the image pipeline that you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_image_pipeline(image_pipeline_arn, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncGetimagepipelineWithRawResponse:
        return self._with_raw_response


class GetimagepipelineWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_image_pipeline(
        self, image_pipeline_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetImagePipelineResponse, GetImagePipelineErrorBody]:
        """Retrieves an image pipeline.

        Args:
            image_pipeline_arn: The Amazon Resource Name (ARN) of the image pipeline that you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetImagePipeline"),
            query_params=[param[str]("imagePipelineArn", image_pipeline_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetImagePipelineResponse],
            error_mapper=get_image_pipeline_error_mapper,
            request_options=request_options,
        )


class AsyncGetimagepipelineWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_image_pipeline(
        self, image_pipeline_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetImagePipelineResponse, GetImagePipelineErrorBody]:
        """Retrieves an image pipeline.

        Args:
            image_pipeline_arn: The Amazon Resource Name (ARN) of the image pipeline that you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetImagePipeline"),
            query_params=[param[str]("imagePipelineArn", image_pipeline_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetImagePipelineResponse],
            error_mapper=get_image_pipeline_error_mapper,
            request_options=request_options,
        )

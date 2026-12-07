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
from ..errors.start_image_pipeline_execution_error import (
    StartImagePipelineExecutionErrorBody,
    start_image_pipeline_execution_error_mapper,
)
from ..models.start_image_pipeline_execution_request import (
    StartImagePipelineExecutionRequest,
    StartImagePipelineExecutionRequestDict,
)
from ..models.start_image_pipeline_execution_response import StartImagePipelineExecutionResponse
from ..server.server import Server


class Startimagepipelineexecution:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StartimagepipelineexecutionWithRawResponse(client, server, auth)

    def start_image_pipeline_execution(
        self,
        *,
        body: StartImagePipelineExecutionRequest | StartImagePipelineExecutionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartImagePipelineExecutionResponse:
        """Manually triggers a pipeline to create an image. You can start a build this way whether the pipeline is
        enabled or disabled. The response returns as soon as Image Builder creates the new image resource and queues the
        build. Use the returned imageBuildVersionArn with GetImage to track build progress.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidRequestException; ResourceInUseException ForbiddenException ResourceNotFoundException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                ResourceNotFoundException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.start_image_pipeline_execution(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> StartimagepipelineexecutionWithRawResponse:
        return self._with_raw_response


class AsyncStartimagepipelineexecution:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStartimagepipelineexecutionWithRawResponse(client, server, auth)

    async def start_image_pipeline_execution(
        self,
        *,
        body: StartImagePipelineExecutionRequest | StartImagePipelineExecutionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartImagePipelineExecutionResponse:
        """Manually triggers a pipeline to create an image. You can start a build this way whether the pipeline is
        enabled or disabled. The response returns as soon as Image Builder creates the new image resource and queues the
        build. Use the returned imageBuildVersionArn with GetImage to track build progress.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidRequestException; ResourceInUseException ForbiddenException ResourceNotFoundException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                ResourceNotFoundException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_image_pipeline_execution(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncStartimagepipelineexecutionWithRawResponse:
        return self._with_raw_response


class StartimagepipelineexecutionWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def start_image_pipeline_execution(
        self,
        *,
        body: StartImagePipelineExecutionRequest | StartImagePipelineExecutionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartImagePipelineExecutionResponse, StartImagePipelineExecutionErrorBody]:
        """Manually triggers a pipeline to create an image. You can start a build this way whether the pipeline is
        enabled or disabled. The response returns as soon as Image Builder creates the new image resource and queues the
        build. Use the returned imageBuildVersionArn with GetImage to track build progress.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/StartImagePipelineExecution"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartImagePipelineExecutionRequest | StartImagePipelineExecutionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartImagePipelineExecutionResponse],
            error_mapper=start_image_pipeline_execution_error_mapper,
            request_options=request_options,
        )


class AsyncStartimagepipelineexecutionWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def start_image_pipeline_execution(
        self,
        *,
        body: StartImagePipelineExecutionRequest | StartImagePipelineExecutionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartImagePipelineExecutionResponse, StartImagePipelineExecutionErrorBody]:
        """Manually triggers a pipeline to create an image. You can start a build this way whether the pipeline is
        enabled or disabled. The response returns as soon as Image Builder creates the new image resource and queues the
        build. Use the returned imageBuildVersionArn with GetImage to track build progress.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/StartImagePipelineExecution"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartImagePipelineExecutionRequest | StartImagePipelineExecutionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartImagePipelineExecutionResponse],
            error_mapper=start_image_pipeline_execution_error_mapper,
            request_options=request_options,
        )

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
from ..errors.create_image_pipeline_error import CreateImagePipelineErrorBody, create_image_pipeline_error_mapper
from ..models.create_image_pipeline_request import CreateImagePipelineRequest, CreateImagePipelineRequestDict
from ..models.create_image_pipeline_response import CreateImagePipelineResponse
from ..server.server import Server


class Createimagepipeline:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CreateimagepipelineWithRawResponse(client, server, auth)

    def create_image_pipeline(
        self,
        *,
        body: CreateImagePipelineRequest | CreateImagePipelineRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateImagePipelineResponse:
        """Creates a new image pipeline. Use image pipelines to automate the creation and distribution of images. You
        must specify exactly one recipe for the pipeline, using either a containerRecipeArn or an imageRecipeArn.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidRequestException; ResourceAlreadyExistsException; ResourceInUseException DryRunOperationException
                ForbiddenException ServiceException ServiceQuotaExceededException ServiceUnavailableException ``error``
                is ``ClientException | ServiceQuotaExceededException | ForbiddenException | DryRunOperationException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.create_image_pipeline(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> CreateimagepipelineWithRawResponse:
        return self._with_raw_response


class AsyncCreateimagepipeline:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCreateimagepipelineWithRawResponse(client, server, auth)

    async def create_image_pipeline(
        self,
        *,
        body: CreateImagePipelineRequest | CreateImagePipelineRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateImagePipelineResponse:
        """Creates a new image pipeline. Use image pipelines to automate the creation and distribution of images. You
        must specify exactly one recipe for the pipeline, using either a containerRecipeArn or an imageRecipeArn.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidRequestException; ResourceAlreadyExistsException; ResourceInUseException DryRunOperationException
                ForbiddenException ServiceException ServiceQuotaExceededException ServiceUnavailableException ``error``
                is ``ClientException | ServiceQuotaExceededException | ForbiddenException | DryRunOperationException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.create_image_pipeline(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCreateimagepipelineWithRawResponse:
        return self._with_raw_response


class CreateimagepipelineWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_image_pipeline(
        self,
        *,
        body: CreateImagePipelineRequest | CreateImagePipelineRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateImagePipelineResponse, CreateImagePipelineErrorBody]:
        """Creates a new image pipeline. Use image pipelines to automate the creation and distribution of images. You
        must specify exactly one recipe for the pipeline, using either a containerRecipeArn or an imageRecipeArn.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/CreateImagePipeline"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateImagePipelineRequest | CreateImagePipelineRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateImagePipelineResponse],
            error_mapper=create_image_pipeline_error_mapper,
            request_options=request_options,
        )


class AsyncCreateimagepipelineWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_image_pipeline(
        self,
        *,
        body: CreateImagePipelineRequest | CreateImagePipelineRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateImagePipelineResponse, CreateImagePipelineErrorBody]:
        """Creates a new image pipeline. Use image pipelines to automate the creation and distribution of images. You
        must specify exactly one recipe for the pipeline, using either a containerRecipeArn or an imageRecipeArn.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/CreateImagePipeline"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateImagePipelineRequest | CreateImagePipelineRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateImagePipelineResponse],
            error_mapper=create_image_pipeline_error_mapper,
            request_options=request_options,
        )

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
from ..errors.update_image_pipeline_error import UpdateImagePipelineErrorBody, update_image_pipeline_error_mapper
from ..models.update_image_pipeline_request import UpdateImagePipelineRequest, UpdateImagePipelineRequestDict
from ..models.update_image_pipeline_response import UpdateImagePipelineResponse
from ..server.server import Server


class Updateimagepipeline:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UpdateimagepipelineWithRawResponse(client, server, auth)

    def update_image_pipeline(
        self,
        *,
        body: UpdateImagePipelineRequest | UpdateImagePipelineRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateImagePipelineResponse:
        """Updates an image pipeline. Use image pipelines to automate the creation and distribution of images. You must
        specify exactly one recipe for your image, using either a containerRecipeArn or an imageRecipeArn. The recipe
        must be the same type, image or container, as the pipeline's current recipe. UpdateImagePipeline does not
        support selective updates. The request replaces the pipeline's entire configuration, so include every setting
        that you want to keep. Any optional property that you omit is removed or reset to its default.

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
        return unwrap(self._with_raw_response.update_image_pipeline(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> UpdateimagepipelineWithRawResponse:
        return self._with_raw_response


class AsyncUpdateimagepipeline:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUpdateimagepipelineWithRawResponse(client, server, auth)

    async def update_image_pipeline(
        self,
        *,
        body: UpdateImagePipelineRequest | UpdateImagePipelineRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateImagePipelineResponse:
        """Updates an image pipeline. Use image pipelines to automate the creation and distribution of images. You must
        specify exactly one recipe for your image, using either a containerRecipeArn or an imageRecipeArn. The recipe
        must be the same type, image or container, as the pipeline's current recipe. UpdateImagePipeline does not
        support selective updates. The request replaces the pipeline's entire configuration, so include every setting
        that you want to keep. Any optional property that you omit is removed or reset to its default.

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
        return unwrap(await self._with_raw_response.update_image_pipeline(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncUpdateimagepipelineWithRawResponse:
        return self._with_raw_response


class UpdateimagepipelineWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def update_image_pipeline(
        self,
        *,
        body: UpdateImagePipelineRequest | UpdateImagePipelineRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateImagePipelineResponse, UpdateImagePipelineErrorBody]:
        """Updates an image pipeline. Use image pipelines to automate the creation and distribution of images. You must
        specify exactly one recipe for your image, using either a containerRecipeArn or an imageRecipeArn. The recipe
        must be the same type, image or container, as the pipeline's current recipe. UpdateImagePipeline does not
        support selective updates. The request replaces the pipeline's entire configuration, so include every setting
        that you want to keep. Any optional property that you omit is removed or reset to its default.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/UpdateImagePipeline"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateImagePipelineRequest | UpdateImagePipelineRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateImagePipelineResponse],
            error_mapper=update_image_pipeline_error_mapper,
            request_options=request_options,
        )


class AsyncUpdateimagepipelineWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def update_image_pipeline(
        self,
        *,
        body: UpdateImagePipelineRequest | UpdateImagePipelineRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateImagePipelineResponse, UpdateImagePipelineErrorBody]:
        """Updates an image pipeline. Use image pipelines to automate the creation and distribution of images. You must
        specify exactly one recipe for your image, using either a containerRecipeArn or an imageRecipeArn. The recipe
        must be the same type, image or container, as the pipeline's current recipe. UpdateImagePipeline does not
        support selective updates. The request replaces the pipeline's entire configuration, so include every setting
        that you want to keep. Any optional property that you omit is removed or reset to its default.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/UpdateImagePipeline"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateImagePipelineRequest | UpdateImagePipelineRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateImagePipelineResponse],
            error_mapper=update_image_pipeline_error_mapper,
            request_options=request_options,
        )

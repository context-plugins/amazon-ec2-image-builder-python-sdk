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
    json_decoder,
    param,
    unwrap,
)
from ..errors.delete_image_pipeline_error import DeleteImagePipelineErrorBody, delete_image_pipeline_error_mapper
from ..models.delete_image_pipeline_response import DeleteImagePipelineResponse
from ..server.server import Server


class Deleteimagepipeline:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DeleteimagepipelineWithRawResponse(client, server, auth)

    def delete_image_pipeline(
        self, image_pipeline_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteImagePipelineResponse:
        """Deletes an image pipeline. Images that the pipeline created aren't deleted - remove those separately with
        DeleteImage. You can delete a pipeline while a build that it started is still running. The build continues
        independently.

        Args:
            image_pipeline_arn: The Amazon Resource Name (ARN) of the image pipeline to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException;
                ResourceDependencyException ForbiddenException ServiceException ServiceUnavailableException ``error`` is
                ``ClientException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_image_pipeline(image_pipeline_arn, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> DeleteimagepipelineWithRawResponse:
        return self._with_raw_response


class AsyncDeleteimagepipeline:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDeleteimagepipelineWithRawResponse(client, server, auth)

    async def delete_image_pipeline(
        self, image_pipeline_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteImagePipelineResponse:
        """Deletes an image pipeline. Images that the pipeline created aren't deleted - remove those separately with
        DeleteImage. You can delete a pipeline while a build that it started is still running. The build continues
        independently.

        Args:
            image_pipeline_arn: The Amazon Resource Name (ARN) of the image pipeline to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException;
                ResourceDependencyException ForbiddenException ServiceException ServiceUnavailableException ``error`` is
                ``ClientException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_image_pipeline(image_pipeline_arn, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDeleteimagepipelineWithRawResponse:
        return self._with_raw_response


class DeleteimagepipelineWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_image_pipeline(
        self, image_pipeline_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteImagePipelineResponse, DeleteImagePipelineErrorBody]:
        """Deletes an image pipeline. Images that the pipeline created aren't deleted - remove those separately with
        DeleteImage. You can delete a pipeline while a build that it started is still running. The build continues
        independently.

        Args:
            image_pipeline_arn: The Amazon Resource Name (ARN) of the image pipeline to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/DeleteImagePipeline"),
            query_params=[param[str]("imagePipelineArn", image_pipeline_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteImagePipelineResponse],
            error_mapper=delete_image_pipeline_error_mapper,
            request_options=request_options,
        )


class AsyncDeleteimagepipelineWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_image_pipeline(
        self, image_pipeline_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteImagePipelineResponse, DeleteImagePipelineErrorBody]:
        """Deletes an image pipeline. Images that the pipeline created aren't deleted - remove those separately with
        DeleteImage. You can delete a pipeline while a build that it started is still running. The build continues
        independently.

        Args:
            image_pipeline_arn: The Amazon Resource Name (ARN) of the image pipeline to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/DeleteImagePipeline"),
            query_params=[param[str]("imagePipelineArn", image_pipeline_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteImagePipelineResponse],
            error_mapper=delete_image_pipeline_error_mapper,
            request_options=request_options,
        )

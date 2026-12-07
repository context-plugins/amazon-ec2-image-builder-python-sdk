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
from ..errors.get_image_error import GetImageErrorBody, get_image_error_mapper
from ..models.get_image_response import GetImageResponse
from ..server.server import Server


class Getimage:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GetimageWithRawResponse(client, server, auth)

    def get_image(
        self, image_build_version_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetImageResponse:
        """Retrieves an image.

        Args:
            image_build_version_arn: The Amazon Resource Name (ARN) of the image that you want to get. You can specify a
                full build version ARN, or a version ARN with or without wildcards (x.x.x, 1.x.x, or 1.0.x). A version
                or wildcard ARN resolves to the latest matching build version that has reached AVAILABLE status. Builds
                that were later deprecated, disabled, or deleted don't resolve. To get an image in any other state, such
                as a failed or in-progress build, specify the full build version ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.get_image(image_build_version_arn, request_options=request_options))

    @property
    def with_raw_response(self) -> GetimageWithRawResponse:
        return self._with_raw_response


class AsyncGetimage:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGetimageWithRawResponse(client, server, auth)

    async def get_image(
        self, image_build_version_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetImageResponse:
        """Retrieves an image.

        Args:
            image_build_version_arn: The Amazon Resource Name (ARN) of the image that you want to get. You can specify a
                full build version ARN, or a version ARN with or without wildcards (x.x.x, 1.x.x, or 1.0.x). A version
                or wildcard ARN resolves to the latest matching build version that has reached AVAILABLE status. Builds
                that were later deprecated, disabled, or deleted don't resolve. To get an image in any other state, such
                as a failed or in-progress build, specify the full build version ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.get_image(image_build_version_arn, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncGetimageWithRawResponse:
        return self._with_raw_response


class GetimageWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_image(
        self, image_build_version_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetImageResponse, GetImageErrorBody]:
        """Retrieves an image.

        Args:
            image_build_version_arn: The Amazon Resource Name (ARN) of the image that you want to get. You can specify a
                full build version ARN, or a version ARN with or without wildcards (x.x.x, 1.x.x, or 1.0.x). A version
                or wildcard ARN resolves to the latest matching build version that has reached AVAILABLE status. Builds
                that were later deprecated, disabled, or deleted don't resolve. To get an image in any other state, such
                as a failed or in-progress build, specify the full build version ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetImage"),
            query_params=[param[str]("imageBuildVersionArn", image_build_version_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetImageResponse],
            error_mapper=get_image_error_mapper,
            request_options=request_options,
        )


class AsyncGetimageWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_image(
        self, image_build_version_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetImageResponse, GetImageErrorBody]:
        """Retrieves an image.

        Args:
            image_build_version_arn: The Amazon Resource Name (ARN) of the image that you want to get. You can specify a
                full build version ARN, or a version ARN with or without wildcards (x.x.x, 1.x.x, or 1.0.x). A version
                or wildcard ARN resolves to the latest matching build version that has reached AVAILABLE status. Builds
                that were later deprecated, disabled, or deleted don't resolve. To get an image in any other state, such
                as a failed or in-progress build, specify the full build version ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetImage"),
            query_params=[param[str]("imageBuildVersionArn", image_build_version_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetImageResponse],
            error_mapper=get_image_error_mapper,
            request_options=request_options,
        )

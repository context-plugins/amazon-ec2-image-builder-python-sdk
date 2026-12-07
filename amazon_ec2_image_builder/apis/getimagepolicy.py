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
from ..errors.get_image_policy_error import GetImagePolicyErrorBody, get_image_policy_error_mapper
from ..models.get_image_policy_response import GetImagePolicyResponse
from ..server.server import Server


class Getimagepolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GetimagepolicyWithRawResponse(client, server, auth)

    def get_image_policy(
        self, image_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetImagePolicyResponse:
        """Retrieves an image policy.

        Args:
            image_arn: The Amazon Resource Name (ARN) of the image whose policy you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ForbiddenException InvalidRequestException
                ResourceNotFoundException ServiceException ServiceUnavailableException ``error`` is
                ``InvalidRequestException | ForbiddenException | ResourceNotFoundException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.get_image_policy(image_arn, request_options=request_options))

    @property
    def with_raw_response(self) -> GetimagepolicyWithRawResponse:
        return self._with_raw_response


class AsyncGetimagepolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGetimagepolicyWithRawResponse(client, server, auth)

    async def get_image_policy(
        self, image_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetImagePolicyResponse:
        """Retrieves an image policy.

        Args:
            image_arn: The Amazon Resource Name (ARN) of the image whose policy you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ForbiddenException InvalidRequestException
                ResourceNotFoundException ServiceException ServiceUnavailableException ``error`` is
                ``InvalidRequestException | ForbiddenException | ResourceNotFoundException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.get_image_policy(image_arn, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncGetimagepolicyWithRawResponse:
        return self._with_raw_response


class GetimagepolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_image_policy(
        self, image_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetImagePolicyResponse, GetImagePolicyErrorBody]:
        """Retrieves an image policy.

        Args:
            image_arn: The Amazon Resource Name (ARN) of the image whose policy you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetImagePolicy"),
            query_params=[param[str]("imageArn", image_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetImagePolicyResponse],
            error_mapper=get_image_policy_error_mapper,
            request_options=request_options,
        )


class AsyncGetimagepolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_image_policy(
        self, image_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetImagePolicyResponse, GetImagePolicyErrorBody]:
        """Retrieves an image policy.

        Args:
            image_arn: The Amazon Resource Name (ARN) of the image whose policy you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetImagePolicy"),
            query_params=[param[str]("imageArn", image_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetImagePolicyResponse],
            error_mapper=get_image_policy_error_mapper,
            request_options=request_options,
        )

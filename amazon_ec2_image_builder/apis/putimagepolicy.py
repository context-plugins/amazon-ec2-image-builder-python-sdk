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
from ..errors.put_image_policy_error import PutImagePolicyErrorBody, put_image_policy_error_mapper
from ..models.put_image_policy_request import PutImagePolicyRequest, PutImagePolicyRequestDict
from ..models.put_image_policy_response import PutImagePolicyResponse
from ..server.server import Server


class Putimagepolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PutimagepolicyWithRawResponse(client, server, auth)

    def put_image_policy(
        self,
        *,
        body: PutImagePolicyRequest | PutImagePolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutImagePolicyResponse:
        """Applies a policy to an image. The preferred way to share resources is with the RAM API CreateResourceShare.
        If you use the PutImagePolicy operation instead, you must also call the RAM API
        PromoteResourceShareCreatedFromPolicy. Otherwise, the resource isn't visible to the principals that it's shared
        with.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidParameterValueException;
                InvalidRequestException ForbiddenException ResourceNotFoundException ServiceException
                ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                ResourceNotFoundException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.put_image_policy(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> PutimagepolicyWithRawResponse:
        return self._with_raw_response


class AsyncPutimagepolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPutimagepolicyWithRawResponse(client, server, auth)

    async def put_image_policy(
        self,
        *,
        body: PutImagePolicyRequest | PutImagePolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutImagePolicyResponse:
        """Applies a policy to an image. The preferred way to share resources is with the RAM API CreateResourceShare.
        If you use the PutImagePolicy operation instead, you must also call the RAM API
        PromoteResourceShareCreatedFromPolicy. Otherwise, the resource isn't visible to the principals that it's shared
        with.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidParameterValueException;
                InvalidRequestException ForbiddenException ResourceNotFoundException ServiceException
                ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                ResourceNotFoundException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.put_image_policy(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncPutimagepolicyWithRawResponse:
        return self._with_raw_response


class PutimagepolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def put_image_policy(
        self,
        *,
        body: PutImagePolicyRequest | PutImagePolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutImagePolicyResponse, PutImagePolicyErrorBody]:
        """Applies a policy to an image. The preferred way to share resources is with the RAM API CreateResourceShare.
        If you use the PutImagePolicy operation instead, you must also call the RAM API
        PromoteResourceShareCreatedFromPolicy. Otherwise, the resource isn't visible to the principals that it's shared
        with.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/PutImagePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PutImagePolicyRequest | PutImagePolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutImagePolicyResponse],
            error_mapper=put_image_policy_error_mapper,
            request_options=request_options,
        )


class AsyncPutimagepolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def put_image_policy(
        self,
        *,
        body: PutImagePolicyRequest | PutImagePolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutImagePolicyResponse, PutImagePolicyErrorBody]:
        """Applies a policy to an image. The preferred way to share resources is with the RAM API CreateResourceShare.
        If you use the PutImagePolicy operation instead, you must also call the RAM API
        PromoteResourceShareCreatedFromPolicy. Otherwise, the resource isn't visible to the principals that it's shared
        with.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/PutImagePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PutImagePolicyRequest | PutImagePolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutImagePolicyResponse],
            error_mapper=put_image_policy_error_mapper,
            request_options=request_options,
        )

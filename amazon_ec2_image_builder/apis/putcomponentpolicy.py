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
from ..errors.put_component_policy_error import PutComponentPolicyErrorBody, put_component_policy_error_mapper
from ..models.put_component_policy_request import PutComponentPolicyRequest, PutComponentPolicyRequestDict
from ..models.put_component_policy_response import PutComponentPolicyResponse
from ..server.server import Server


class Putcomponentpolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PutcomponentpolicyWithRawResponse(client, server, auth)

    def put_component_policy(
        self,
        *,
        body: PutComponentPolicyRequest | PutComponentPolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutComponentPolicyResponse:
        """Applies a policy to a component. The preferred way to share resources is with the RAM API
        CreateResourceShare. If you use the PutComponentPolicy operation instead, you must also call the RAM API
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
        return unwrap(self._with_raw_response.put_component_policy(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> PutcomponentpolicyWithRawResponse:
        return self._with_raw_response


class AsyncPutcomponentpolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPutcomponentpolicyWithRawResponse(client, server, auth)

    async def put_component_policy(
        self,
        *,
        body: PutComponentPolicyRequest | PutComponentPolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutComponentPolicyResponse:
        """Applies a policy to a component. The preferred way to share resources is with the RAM API
        CreateResourceShare. If you use the PutComponentPolicy operation instead, you must also call the RAM API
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
        return unwrap(await self._with_raw_response.put_component_policy(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncPutcomponentpolicyWithRawResponse:
        return self._with_raw_response


class PutcomponentpolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def put_component_policy(
        self,
        *,
        body: PutComponentPolicyRequest | PutComponentPolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutComponentPolicyResponse, PutComponentPolicyErrorBody]:
        """Applies a policy to a component. The preferred way to share resources is with the RAM API
        CreateResourceShare. If you use the PutComponentPolicy operation instead, you must also call the RAM API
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
            url_template=self._server.default("/PutComponentPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PutComponentPolicyRequest | PutComponentPolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutComponentPolicyResponse],
            error_mapper=put_component_policy_error_mapper,
            request_options=request_options,
        )


class AsyncPutcomponentpolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def put_component_policy(
        self,
        *,
        body: PutComponentPolicyRequest | PutComponentPolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutComponentPolicyResponse, PutComponentPolicyErrorBody]:
        """Applies a policy to a component. The preferred way to share resources is with the RAM API
        CreateResourceShare. If you use the PutComponentPolicy operation instead, you must also call the RAM API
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
            url_template=self._server.default("/PutComponentPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PutComponentPolicyRequest | PutComponentPolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutComponentPolicyResponse],
            error_mapper=put_component_policy_error_mapper,
            request_options=request_options,
        )

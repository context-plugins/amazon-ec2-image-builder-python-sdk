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
from ..errors.get_component_policy_error import GetComponentPolicyErrorBody, get_component_policy_error_mapper
from ..models.get_component_policy_response import GetComponentPolicyResponse
from ..server.server import Server


class Getcomponentpolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GetcomponentpolicyWithRawResponse(client, server, auth)

    def get_component_policy(
        self, component_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetComponentPolicyResponse:
        """Retrieves a component policy.

        Args:
            component_arn: The Amazon Resource Name (ARN) of the component whose policy you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ForbiddenException InvalidRequestException
                ResourceNotFoundException ServiceException ServiceUnavailableException ``error`` is
                ``InvalidRequestException | ForbiddenException | ResourceNotFoundException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.get_component_policy(component_arn, request_options=request_options))

    @property
    def with_raw_response(self) -> GetcomponentpolicyWithRawResponse:
        return self._with_raw_response


class AsyncGetcomponentpolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGetcomponentpolicyWithRawResponse(client, server, auth)

    async def get_component_policy(
        self, component_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetComponentPolicyResponse:
        """Retrieves a component policy.

        Args:
            component_arn: The Amazon Resource Name (ARN) of the component whose policy you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ForbiddenException InvalidRequestException
                ResourceNotFoundException ServiceException ServiceUnavailableException ``error`` is
                ``InvalidRequestException | ForbiddenException | ResourceNotFoundException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_component_policy(component_arn, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncGetcomponentpolicyWithRawResponse:
        return self._with_raw_response


class GetcomponentpolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_component_policy(
        self, component_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetComponentPolicyResponse, GetComponentPolicyErrorBody]:
        """Retrieves a component policy.

        Args:
            component_arn: The Amazon Resource Name (ARN) of the component whose policy you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetComponentPolicy"),
            query_params=[param[str]("componentArn", component_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetComponentPolicyResponse],
            error_mapper=get_component_policy_error_mapper,
            request_options=request_options,
        )


class AsyncGetcomponentpolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_component_policy(
        self, component_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetComponentPolicyResponse, GetComponentPolicyErrorBody]:
        """Retrieves a component policy.

        Args:
            component_arn: The Amazon Resource Name (ARN) of the component whose policy you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetComponentPolicy"),
            query_params=[param[str]("componentArn", component_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetComponentPolicyResponse],
            error_mapper=get_component_policy_error_mapper,
            request_options=request_options,
        )

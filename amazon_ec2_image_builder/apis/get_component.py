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
from ..errors.get_component_error import GetComponentErrorBody, get_component_error_mapper
from ..models.get_component_response import GetComponentResponse
from ..server.server import Server


class GetComponent:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GetComponentWithRawResponse(client, server, auth)

    def get_component(
        self, component_build_version_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetComponentResponse:
        """Retrieves a component object.

        Args:
            component_build_version_arn: The Amazon Resource Name (ARN) of the component that you want to get. You can
                specify a build version ARN, or a component version ARN. The version can use the x wildcard in trailing
                positions, for example 1.0.x or 1.x.x. Version ARNs resolve to the latest available matching component
                build version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.get_component(component_build_version_arn, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> GetComponentWithRawResponse:
        return self._with_raw_response


class AsyncGetComponent:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGetComponentWithRawResponse(client, server, auth)

    async def get_component(
        self, component_build_version_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetComponentResponse:
        """Retrieves a component object.

        Args:
            component_build_version_arn: The Amazon Resource Name (ARN) of the component that you want to get. You can
                specify a build version ARN, or a component version ARN. The version can use the x wildcard in trailing
                positions, for example 1.0.x or 1.x.x. Version ARNs resolve to the latest available matching component
                build version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_component(component_build_version_arn, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncGetComponentWithRawResponse:
        return self._with_raw_response


class GetComponentWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_component(
        self, component_build_version_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetComponentResponse, GetComponentErrorBody]:
        """Retrieves a component object.

        Args:
            component_build_version_arn: The Amazon Resource Name (ARN) of the component that you want to get. You can
                specify a build version ARN, or a component version ARN. The version can use the x wildcard in trailing
                positions, for example 1.0.x or 1.x.x. Version ARNs resolve to the latest available matching component
                build version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetComponent"),
            query_params=[param[str]("componentBuildVersionArn", component_build_version_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetComponentResponse],
            error_mapper=get_component_error_mapper,
            request_options=request_options,
        )


class AsyncGetComponentWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_component(
        self, component_build_version_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetComponentResponse, GetComponentErrorBody]:
        """Retrieves a component object.

        Args:
            component_build_version_arn: The Amazon Resource Name (ARN) of the component that you want to get. You can
                specify a build version ARN, or a component version ARN. The version can use the x wildcard in trailing
                positions, for example 1.0.x or 1.x.x. Version ARNs resolve to the latest available matching component
                build version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetComponent"),
            query_params=[param[str]("componentBuildVersionArn", component_build_version_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetComponentResponse],
            error_mapper=get_component_error_mapper,
            request_options=request_options,
        )

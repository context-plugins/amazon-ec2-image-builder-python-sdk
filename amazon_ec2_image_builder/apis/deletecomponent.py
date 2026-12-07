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
from ..errors.delete_component_error import DeleteComponentErrorBody, delete_component_error_mapper
from ..models.delete_component_response import DeleteComponentResponse
from ..server.server import Server


class Deletecomponent:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DeletecomponentWithRawResponse(client, server, auth)

    def delete_component(
        self, component_build_version_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteComponentResponse:
        """Deletes a component build version. The request fails with ResourceDependencyException if an image recipe or
        container recipe references this component version. It also fails if the component build version is shared with
        other accounts.

        Args:
            component_build_version_arn: The Amazon Resource Name (ARN) of the component build version to delete.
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
            self._with_raw_response.delete_component(component_build_version_arn, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> DeletecomponentWithRawResponse:
        return self._with_raw_response


class AsyncDeletecomponent:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDeletecomponentWithRawResponse(client, server, auth)

    async def delete_component(
        self, component_build_version_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteComponentResponse:
        """Deletes a component build version. The request fails with ResourceDependencyException if an image recipe or
        container recipe references this component version. It also fails if the component build version is shared with
        other accounts.

        Args:
            component_build_version_arn: The Amazon Resource Name (ARN) of the component build version to delete.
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
            await self._with_raw_response.delete_component(component_build_version_arn, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDeletecomponentWithRawResponse:
        return self._with_raw_response


class DeletecomponentWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_component(
        self, component_build_version_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteComponentResponse, DeleteComponentErrorBody]:
        """Deletes a component build version. The request fails with ResourceDependencyException if an image recipe or
        container recipe references this component version. It also fails if the component build version is shared with
        other accounts.

        Args:
            component_build_version_arn: The Amazon Resource Name (ARN) of the component build version to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/DeleteComponent"),
            query_params=[param[str]("componentBuildVersionArn", component_build_version_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteComponentResponse],
            error_mapper=delete_component_error_mapper,
            request_options=request_options,
        )


class AsyncDeletecomponentWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_component(
        self, component_build_version_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteComponentResponse, DeleteComponentErrorBody]:
        """Deletes a component build version. The request fails with ResourceDependencyException if an image recipe or
        container recipe references this component version. It also fails if the component build version is shared with
        other accounts.

        Args:
            component_build_version_arn: The Amazon Resource Name (ARN) of the component build version to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/DeleteComponent"),
            query_params=[param[str]("componentBuildVersionArn", component_build_version_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteComponentResponse],
            error_mapper=delete_component_error_mapper,
            request_options=request_options,
        )

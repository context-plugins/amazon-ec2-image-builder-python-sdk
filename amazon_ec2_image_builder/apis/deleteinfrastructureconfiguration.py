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
from ..errors.delete_infrastructure_configuration_error import (
    DeleteInfrastructureConfigurationErrorBody,
    delete_infrastructure_configuration_error_mapper,
)
from ..models.delete_infrastructure_configuration_response import DeleteInfrastructureConfigurationResponse
from ..server.server import Server


class Deleteinfrastructureconfiguration:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DeleteinfrastructureconfigurationWithRawResponse(client, server, auth)

    def delete_infrastructure_configuration(
        self, infrastructure_configuration_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteInfrastructureConfigurationResponse:
        """Deletes an infrastructure configuration. You can't delete a configuration that an image pipeline still
        references. The request fails with ResourceDependencyException. Update or delete the referencing pipelines
        first.

        Args:
            infrastructure_configuration_arn: The Amazon Resource Name (ARN) of the infrastructure configuration to
                delete.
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
            self._with_raw_response.delete_infrastructure_configuration(
                infrastructure_configuration_arn, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DeleteinfrastructureconfigurationWithRawResponse:
        return self._with_raw_response


class AsyncDeleteinfrastructureconfiguration:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDeleteinfrastructureconfigurationWithRawResponse(client, server, auth)

    async def delete_infrastructure_configuration(
        self, infrastructure_configuration_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteInfrastructureConfigurationResponse:
        """Deletes an infrastructure configuration. You can't delete a configuration that an image pipeline still
        references. The request fails with ResourceDependencyException. Update or delete the referencing pipelines
        first.

        Args:
            infrastructure_configuration_arn: The Amazon Resource Name (ARN) of the infrastructure configuration to
                delete.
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
            await self._with_raw_response.delete_infrastructure_configuration(
                infrastructure_configuration_arn, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDeleteinfrastructureconfigurationWithRawResponse:
        return self._with_raw_response


class DeleteinfrastructureconfigurationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_infrastructure_configuration(
        self, infrastructure_configuration_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteInfrastructureConfigurationResponse, DeleteInfrastructureConfigurationErrorBody]:
        """Deletes an infrastructure configuration. You can't delete a configuration that an image pipeline still
        references. The request fails with ResourceDependencyException. Update or delete the referencing pipelines
        first.

        Args:
            infrastructure_configuration_arn: The Amazon Resource Name (ARN) of the infrastructure configuration to
                delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/DeleteInfrastructureConfiguration"),
            query_params=[param[str]("infrastructureConfigurationArn", infrastructure_configuration_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteInfrastructureConfigurationResponse],
            error_mapper=delete_infrastructure_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncDeleteinfrastructureconfigurationWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def delete_infrastructure_configuration(
        self, infrastructure_configuration_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteInfrastructureConfigurationResponse, DeleteInfrastructureConfigurationErrorBody]:
        """Deletes an infrastructure configuration. You can't delete a configuration that an image pipeline still
        references. The request fails with ResourceDependencyException. Update or delete the referencing pipelines
        first.

        Args:
            infrastructure_configuration_arn: The Amazon Resource Name (ARN) of the infrastructure configuration to
                delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/DeleteInfrastructureConfiguration"),
            query_params=[param[str]("infrastructureConfigurationArn", infrastructure_configuration_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteInfrastructureConfigurationResponse],
            error_mapper=delete_infrastructure_configuration_error_mapper,
            request_options=request_options,
        )

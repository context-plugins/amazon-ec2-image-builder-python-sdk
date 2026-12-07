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
from ..errors.delete_distribution_configuration_error import (
    DeleteDistributionConfigurationErrorBody,
    delete_distribution_configuration_error_mapper,
)
from ..models.delete_distribution_configuration_response import DeleteDistributionConfigurationResponse
from ..server.server import Server


class Deletedistributionconfiguration:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DeletedistributionconfigurationWithRawResponse(client, server, auth)

    def delete_distribution_configuration(
        self, distribution_configuration_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteDistributionConfigurationResponse:
        """Deletes a distribution configuration. You can't delete a configuration that an image pipeline still
        references. The request fails with ResourceDependencyException. Update or delete the referencing pipelines
        first.

        Args:
            distribution_configuration_arn: The Amazon Resource Name (ARN) of the distribution configuration to delete.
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
            self._with_raw_response.delete_distribution_configuration(
                distribution_configuration_arn, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DeletedistributionconfigurationWithRawResponse:
        return self._with_raw_response


class AsyncDeletedistributionconfiguration:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDeletedistributionconfigurationWithRawResponse(client, server, auth)

    async def delete_distribution_configuration(
        self, distribution_configuration_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteDistributionConfigurationResponse:
        """Deletes a distribution configuration. You can't delete a configuration that an image pipeline still
        references. The request fails with ResourceDependencyException. Update or delete the referencing pipelines
        first.

        Args:
            distribution_configuration_arn: The Amazon Resource Name (ARN) of the distribution configuration to delete.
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
            await self._with_raw_response.delete_distribution_configuration(
                distribution_configuration_arn, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDeletedistributionconfigurationWithRawResponse:
        return self._with_raw_response


class DeletedistributionconfigurationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_distribution_configuration(
        self, distribution_configuration_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteDistributionConfigurationResponse, DeleteDistributionConfigurationErrorBody]:
        """Deletes a distribution configuration. You can't delete a configuration that an image pipeline still
        references. The request fails with ResourceDependencyException. Update or delete the referencing pipelines
        first.

        Args:
            distribution_configuration_arn: The Amazon Resource Name (ARN) of the distribution configuration to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/DeleteDistributionConfiguration"),
            query_params=[param[str]("distributionConfigurationArn", distribution_configuration_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteDistributionConfigurationResponse],
            error_mapper=delete_distribution_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncDeletedistributionconfigurationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_distribution_configuration(
        self, distribution_configuration_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteDistributionConfigurationResponse, DeleteDistributionConfigurationErrorBody]:
        """Deletes a distribution configuration. You can't delete a configuration that an image pipeline still
        references. The request fails with ResourceDependencyException. Update or delete the referencing pipelines
        first.

        Args:
            distribution_configuration_arn: The Amazon Resource Name (ARN) of the distribution configuration to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/DeleteDistributionConfiguration"),
            query_params=[param[str]("distributionConfigurationArn", distribution_configuration_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteDistributionConfigurationResponse],
            error_mapper=delete_distribution_configuration_error_mapper,
            request_options=request_options,
        )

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
from ..errors.update_distribution_configuration_error import (
    UpdateDistributionConfigurationErrorBody,
    update_distribution_configuration_error_mapper,
)
from ..models.update_distribution_configuration_request import (
    UpdateDistributionConfigurationRequest,
    UpdateDistributionConfigurationRequestDict,
)
from ..models.update_distribution_configuration_response import UpdateDistributionConfigurationResponse
from ..server.server import Server


class Updatedistributionconfiguration:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UpdatedistributionconfigurationWithRawResponse(client, server, auth)

    def update_distribution_configuration(
        self,
        *,
        body: UpdateDistributionConfigurationRequest | UpdateDistributionConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateDistributionConfigurationResponse:
        """Updates a distribution configuration. Distribution configurations define and configure the outputs for your
        images, including the target Regions, accounts, and settings for each Region. This operation doesn't support
        selective updates. The request replaces the stored configuration, so include every setting that you want to
        keep.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidParameterCombinationException; InvalidRequestException; ResourceInUseException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.update_distribution_configuration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> UpdatedistributionconfigurationWithRawResponse:
        return self._with_raw_response


class AsyncUpdatedistributionconfiguration:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUpdatedistributionconfigurationWithRawResponse(client, server, auth)

    async def update_distribution_configuration(
        self,
        *,
        body: UpdateDistributionConfigurationRequest | UpdateDistributionConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateDistributionConfigurationResponse:
        """Updates a distribution configuration. Distribution configurations define and configure the outputs for your
        images, including the target Regions, accounts, and settings for each Region. This operation doesn't support
        selective updates. The request replaces the stored configuration, so include every setting that you want to
        keep.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidParameterCombinationException; InvalidRequestException; ResourceInUseException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_distribution_configuration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncUpdatedistributionconfigurationWithRawResponse:
        return self._with_raw_response


class UpdatedistributionconfigurationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def update_distribution_configuration(
        self,
        *,
        body: UpdateDistributionConfigurationRequest | UpdateDistributionConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDistributionConfigurationResponse, UpdateDistributionConfigurationErrorBody]:
        """Updates a distribution configuration. Distribution configurations define and configure the outputs for your
        images, including the target Regions, accounts, and settings for each Region. This operation doesn't support
        selective updates. The request replaces the stored configuration, so include every setting that you want to
        keep.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/UpdateDistributionConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateDistributionConfigurationRequest | UpdateDistributionConfigurationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateDistributionConfigurationResponse],
            error_mapper=update_distribution_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncUpdatedistributionconfigurationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def update_distribution_configuration(
        self,
        *,
        body: UpdateDistributionConfigurationRequest | UpdateDistributionConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDistributionConfigurationResponse, UpdateDistributionConfigurationErrorBody]:
        """Updates a distribution configuration. Distribution configurations define and configure the outputs for your
        images, including the target Regions, accounts, and settings for each Region. This operation doesn't support
        selective updates. The request replaces the stored configuration, so include every setting that you want to
        keep.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/UpdateDistributionConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateDistributionConfigurationRequest | UpdateDistributionConfigurationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateDistributionConfigurationResponse],
            error_mapper=update_distribution_configuration_error_mapper,
            request_options=request_options,
        )

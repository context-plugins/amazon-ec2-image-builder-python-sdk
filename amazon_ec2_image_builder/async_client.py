from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.cancelimagecreation import AsyncCancelimagecreation
from .apis.create_image import AsyncCreateImage
from .apis.createcomponent import AsyncCreatecomponent
from .apis.createcontainerrecipe import AsyncCreatecontainerrecipe
from .apis.createdistributionconfiguration import AsyncCreatedistributionconfiguration
from .apis.createimagepipeline import AsyncCreateimagepipeline
from .apis.createimagerecipe import AsyncCreateimagerecipe
from .apis.createinfrastructureconfiguration import AsyncCreateinfrastructureconfiguration
from .apis.deletecomponent import AsyncDeletecomponent
from .apis.deletecontainerrecipe import AsyncDeletecontainerrecipe
from .apis.deletedistributionconfiguration import AsyncDeletedistributionconfiguration
from .apis.deleteimage import AsyncDeleteimage
from .apis.deleteimagepipeline import AsyncDeleteimagepipeline
from .apis.deleteimagerecipe import AsyncDeleteimagerecipe
from .apis.deleteinfrastructureconfiguration import AsyncDeleteinfrastructureconfiguration
from .apis.get_component import AsyncGetComponent
from .apis.getcomponentpolicy import AsyncGetcomponentpolicy
from .apis.getcontainerrecipe import AsyncGetcontainerrecipe
from .apis.getcontainerrecipepolicy import AsyncGetcontainerrecipepolicy
from .apis.getdistributionconfiguration import AsyncGetdistributionconfiguration
from .apis.getimage import AsyncGetimage
from .apis.getimagepipeline import AsyncGetimagepipeline
from .apis.getimagepolicy import AsyncGetimagepolicy
from .apis.getimagerecipe import AsyncGetimagerecipe
from .apis.getimagerecipepolicy import AsyncGetimagerecipepolicy
from .apis.getinfrastructureconfiguration import AsyncGetinfrastructureconfiguration
from .apis.getworkflowexecution import AsyncGetworkflowexecution
from .apis.getworkflowstepexecution import AsyncGetworkflowstepexecution
from .apis.importcomponent import AsyncImportcomponent
from .apis.importvmimage import AsyncImportvmimage
from .apis.list_components import AsyncListComponents
from .apis.list_images import AsyncListImages
from .apis.listcomponentbuildversions import AsyncListcomponentbuildversions
from .apis.listcontainerrecipes import AsyncListcontainerrecipes
from .apis.listdistributionconfigurations import AsyncListdistributionconfigurations
from .apis.listimagebuildversions import AsyncListimagebuildversions
from .apis.listimagepackages import AsyncListimagepackages
from .apis.listimagepipelineimages import AsyncListimagepipelineimages
from .apis.listimagepipelines import AsyncListimagepipelines
from .apis.listimagerecipes import AsyncListimagerecipes
from .apis.listimagescanfindingaggregations import AsyncListimagescanfindingaggregations
from .apis.listimagescanfindings import AsyncListimagescanfindings
from .apis.listinfrastructureconfigurations import AsyncListinfrastructureconfigurations
from .apis.listworkflowexecutions import AsyncListworkflowexecutions
from .apis.listworkflowstepexecutions import AsyncListworkflowstepexecutions
from .apis.operations import AsyncOperations
from .apis.putcomponentpolicy import AsyncPutcomponentpolicy
from .apis.putcontainerrecipepolicy import AsyncPutcontainerrecipepolicy
from .apis.putimagepolicy import AsyncPutimagepolicy
from .apis.putimagerecipepolicy import AsyncPutimagerecipepolicy
from .apis.startimagepipelineexecution import AsyncStartimagepipelineexecution
from .apis.tags import AsyncTags
from .apis.updatedistributionconfiguration import AsyncUpdatedistributionconfiguration
from .apis.updateimagepipeline import AsyncUpdateimagepipeline
from .apis.updateinfrastructureconfiguration import AsyncUpdateinfrastructureconfiguration
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonEc2ImageBuilderClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncAmazonEc2ImageBuilderClient(BaseAmazonEc2ImageBuilderClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonEc2ImageBuilderClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_EC2_IMAGE_BUILDER_SIGV4", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def cancelimagecreation(self) -> AsyncCancelimagecreation:
        return AsyncCancelimagecreation(self._raw_client, self._server, self._auth)

    @cached_property
    def create_image(self) -> AsyncCreateImage:
        return AsyncCreateImage(self._raw_client, self._server, self._auth)

    @cached_property
    def createcomponent(self) -> AsyncCreatecomponent:
        return AsyncCreatecomponent(self._raw_client, self._server, self._auth)

    @cached_property
    def createcontainerrecipe(self) -> AsyncCreatecontainerrecipe:
        return AsyncCreatecontainerrecipe(self._raw_client, self._server, self._auth)

    @cached_property
    def createdistributionconfiguration(self) -> AsyncCreatedistributionconfiguration:
        return AsyncCreatedistributionconfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def createimagepipeline(self) -> AsyncCreateimagepipeline:
        return AsyncCreateimagepipeline(self._raw_client, self._server, self._auth)

    @cached_property
    def createimagerecipe(self) -> AsyncCreateimagerecipe:
        return AsyncCreateimagerecipe(self._raw_client, self._server, self._auth)

    @cached_property
    def createinfrastructureconfiguration(self) -> AsyncCreateinfrastructureconfiguration:
        return AsyncCreateinfrastructureconfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def deletecomponent(self) -> AsyncDeletecomponent:
        return AsyncDeletecomponent(self._raw_client, self._server, self._auth)

    @cached_property
    def deletecontainerrecipe(self) -> AsyncDeletecontainerrecipe:
        return AsyncDeletecontainerrecipe(self._raw_client, self._server, self._auth)

    @cached_property
    def deletedistributionconfiguration(self) -> AsyncDeletedistributionconfiguration:
        return AsyncDeletedistributionconfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def deleteimage(self) -> AsyncDeleteimage:
        return AsyncDeleteimage(self._raw_client, self._server, self._auth)

    @cached_property
    def deleteimagepipeline(self) -> AsyncDeleteimagepipeline:
        return AsyncDeleteimagepipeline(self._raw_client, self._server, self._auth)

    @cached_property
    def deleteimagerecipe(self) -> AsyncDeleteimagerecipe:
        return AsyncDeleteimagerecipe(self._raw_client, self._server, self._auth)

    @cached_property
    def deleteinfrastructureconfiguration(self) -> AsyncDeleteinfrastructureconfiguration:
        return AsyncDeleteinfrastructureconfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def get_component(self) -> AsyncGetComponent:
        return AsyncGetComponent(self._raw_client, self._server, self._auth)

    @cached_property
    def getcomponentpolicy(self) -> AsyncGetcomponentpolicy:
        return AsyncGetcomponentpolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def getcontainerrecipe(self) -> AsyncGetcontainerrecipe:
        return AsyncGetcontainerrecipe(self._raw_client, self._server, self._auth)

    @cached_property
    def getcontainerrecipepolicy(self) -> AsyncGetcontainerrecipepolicy:
        return AsyncGetcontainerrecipepolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def getdistributionconfiguration(self) -> AsyncGetdistributionconfiguration:
        return AsyncGetdistributionconfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def getimage(self) -> AsyncGetimage:
        return AsyncGetimage(self._raw_client, self._server, self._auth)

    @cached_property
    def getimagepipeline(self) -> AsyncGetimagepipeline:
        return AsyncGetimagepipeline(self._raw_client, self._server, self._auth)

    @cached_property
    def getimagepolicy(self) -> AsyncGetimagepolicy:
        return AsyncGetimagepolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def getimagerecipe(self) -> AsyncGetimagerecipe:
        return AsyncGetimagerecipe(self._raw_client, self._server, self._auth)

    @cached_property
    def getimagerecipepolicy(self) -> AsyncGetimagerecipepolicy:
        return AsyncGetimagerecipepolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def getinfrastructureconfiguration(self) -> AsyncGetinfrastructureconfiguration:
        return AsyncGetinfrastructureconfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def getworkflowexecution(self) -> AsyncGetworkflowexecution:
        return AsyncGetworkflowexecution(self._raw_client, self._server, self._auth)

    @cached_property
    def getworkflowstepexecution(self) -> AsyncGetworkflowstepexecution:
        return AsyncGetworkflowstepexecution(self._raw_client, self._server, self._auth)

    @cached_property
    def importcomponent(self) -> AsyncImportcomponent:
        return AsyncImportcomponent(self._raw_client, self._server, self._auth)

    @cached_property
    def importvmimage(self) -> AsyncImportvmimage:
        return AsyncImportvmimage(self._raw_client, self._server, self._auth)

    @cached_property
    def list_components(self) -> AsyncListComponents:
        return AsyncListComponents(self._raw_client, self._server, self._auth)

    @cached_property
    def list_images(self) -> AsyncListImages:
        return AsyncListImages(self._raw_client, self._server, self._auth)

    @cached_property
    def listcomponentbuildversions(self) -> AsyncListcomponentbuildversions:
        return AsyncListcomponentbuildversions(self._raw_client, self._server, self._auth)

    @cached_property
    def listcontainerrecipes(self) -> AsyncListcontainerrecipes:
        return AsyncListcontainerrecipes(self._raw_client, self._server, self._auth)

    @cached_property
    def listdistributionconfigurations(self) -> AsyncListdistributionconfigurations:
        return AsyncListdistributionconfigurations(self._raw_client, self._server, self._auth)

    @cached_property
    def listimagebuildversions(self) -> AsyncListimagebuildversions:
        return AsyncListimagebuildversions(self._raw_client, self._server, self._auth)

    @cached_property
    def listimagepackages(self) -> AsyncListimagepackages:
        return AsyncListimagepackages(self._raw_client, self._server, self._auth)

    @cached_property
    def listimagepipelineimages(self) -> AsyncListimagepipelineimages:
        return AsyncListimagepipelineimages(self._raw_client, self._server, self._auth)

    @cached_property
    def listimagepipelines(self) -> AsyncListimagepipelines:
        return AsyncListimagepipelines(self._raw_client, self._server, self._auth)

    @cached_property
    def listimagerecipes(self) -> AsyncListimagerecipes:
        return AsyncListimagerecipes(self._raw_client, self._server, self._auth)

    @cached_property
    def listimagescanfindingaggregations(self) -> AsyncListimagescanfindingaggregations:
        return AsyncListimagescanfindingaggregations(self._raw_client, self._server, self._auth)

    @cached_property
    def listimagescanfindings(self) -> AsyncListimagescanfindings:
        return AsyncListimagescanfindings(self._raw_client, self._server, self._auth)

    @cached_property
    def listinfrastructureconfigurations(self) -> AsyncListinfrastructureconfigurations:
        return AsyncListinfrastructureconfigurations(self._raw_client, self._server, self._auth)

    @cached_property
    def listworkflowexecutions(self) -> AsyncListworkflowexecutions:
        return AsyncListworkflowexecutions(self._raw_client, self._server, self._auth)

    @cached_property
    def listworkflowstepexecutions(self) -> AsyncListworkflowstepexecutions:
        return AsyncListworkflowstepexecutions(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def putcomponentpolicy(self) -> AsyncPutcomponentpolicy:
        return AsyncPutcomponentpolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def putcontainerrecipepolicy(self) -> AsyncPutcontainerrecipepolicy:
        return AsyncPutcontainerrecipepolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def putimagepolicy(self) -> AsyncPutimagepolicy:
        return AsyncPutimagepolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def putimagerecipepolicy(self) -> AsyncPutimagerecipepolicy:
        return AsyncPutimagerecipepolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def startimagepipelineexecution(self) -> AsyncStartimagepipelineexecution:
        return AsyncStartimagepipelineexecution(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> AsyncTags:
        return AsyncTags(self._raw_client, self._server, self._auth)

    @cached_property
    def updatedistributionconfiguration(self) -> AsyncUpdatedistributionconfiguration:
        return AsyncUpdatedistributionconfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def updateimagepipeline(self) -> AsyncUpdateimagepipeline:
        return AsyncUpdateimagepipeline(self._raw_client, self._server, self._auth)

    @cached_property
    def updateinfrastructureconfiguration(self) -> AsyncUpdateinfrastructureconfiguration:
        return AsyncUpdateinfrastructureconfiguration(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonEc2ImageBuilderClient

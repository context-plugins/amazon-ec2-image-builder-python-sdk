from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.cancelimagecreation import Cancelimagecreation
from .apis.create_image import CreateImage
from .apis.createcomponent import Createcomponent
from .apis.createcontainerrecipe import Createcontainerrecipe
from .apis.createdistributionconfiguration import Createdistributionconfiguration
from .apis.createimagepipeline import Createimagepipeline
from .apis.createimagerecipe import Createimagerecipe
from .apis.createinfrastructureconfiguration import Createinfrastructureconfiguration
from .apis.deletecomponent import Deletecomponent
from .apis.deletecontainerrecipe import Deletecontainerrecipe
from .apis.deletedistributionconfiguration import Deletedistributionconfiguration
from .apis.deleteimage import Deleteimage
from .apis.deleteimagepipeline import Deleteimagepipeline
from .apis.deleteimagerecipe import Deleteimagerecipe
from .apis.deleteinfrastructureconfiguration import Deleteinfrastructureconfiguration
from .apis.get_component import GetComponent
from .apis.getcomponentpolicy import Getcomponentpolicy
from .apis.getcontainerrecipe import Getcontainerrecipe
from .apis.getcontainerrecipepolicy import Getcontainerrecipepolicy
from .apis.getdistributionconfiguration import Getdistributionconfiguration
from .apis.getimage import Getimage
from .apis.getimagepipeline import Getimagepipeline
from .apis.getimagepolicy import Getimagepolicy
from .apis.getimagerecipe import Getimagerecipe
from .apis.getimagerecipepolicy import Getimagerecipepolicy
from .apis.getinfrastructureconfiguration import Getinfrastructureconfiguration
from .apis.getworkflowexecution import Getworkflowexecution
from .apis.getworkflowstepexecution import Getworkflowstepexecution
from .apis.importcomponent import Importcomponent
from .apis.importvmimage import Importvmimage
from .apis.list_components import ListComponents
from .apis.list_images import ListImages
from .apis.listcomponentbuildversions import Listcomponentbuildversions
from .apis.listcontainerrecipes import Listcontainerrecipes
from .apis.listdistributionconfigurations import Listdistributionconfigurations
from .apis.listimagebuildversions import Listimagebuildversions
from .apis.listimagepackages import Listimagepackages
from .apis.listimagepipelineimages import Listimagepipelineimages
from .apis.listimagepipelines import Listimagepipelines
from .apis.listimagerecipes import Listimagerecipes
from .apis.listimagescanfindingaggregations import Listimagescanfindingaggregations
from .apis.listimagescanfindings import Listimagescanfindings
from .apis.listinfrastructureconfigurations import Listinfrastructureconfigurations
from .apis.listworkflowexecutions import Listworkflowexecutions
from .apis.listworkflowstepexecutions import Listworkflowstepexecutions
from .apis.operations import Operations
from .apis.putcomponentpolicy import Putcomponentpolicy
from .apis.putcontainerrecipepolicy import Putcontainerrecipepolicy
from .apis.putimagepolicy import Putimagepolicy
from .apis.putimagerecipepolicy import Putimagerecipepolicy
from .apis.startimagepipelineexecution import Startimagepipelineexecution
from .apis.tags import Tags
from .apis.updatedistributionconfiguration import Updatedistributionconfiguration
from .apis.updateimagepipeline import Updateimagepipeline
from .apis.updateinfrastructureconfiguration import Updateinfrastructureconfiguration
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonEc2ImageBuilderClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class AmazonEc2ImageBuilderClient(BaseAmazonEc2ImageBuilderClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def cancelimagecreation(self) -> Cancelimagecreation:
        return Cancelimagecreation(self._raw_client, self._server, self._auth)

    @cached_property
    def create_image(self) -> CreateImage:
        return CreateImage(self._raw_client, self._server, self._auth)

    @cached_property
    def createcomponent(self) -> Createcomponent:
        return Createcomponent(self._raw_client, self._server, self._auth)

    @cached_property
    def createcontainerrecipe(self) -> Createcontainerrecipe:
        return Createcontainerrecipe(self._raw_client, self._server, self._auth)

    @cached_property
    def createdistributionconfiguration(self) -> Createdistributionconfiguration:
        return Createdistributionconfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def createimagepipeline(self) -> Createimagepipeline:
        return Createimagepipeline(self._raw_client, self._server, self._auth)

    @cached_property
    def createimagerecipe(self) -> Createimagerecipe:
        return Createimagerecipe(self._raw_client, self._server, self._auth)

    @cached_property
    def createinfrastructureconfiguration(self) -> Createinfrastructureconfiguration:
        return Createinfrastructureconfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def deletecomponent(self) -> Deletecomponent:
        return Deletecomponent(self._raw_client, self._server, self._auth)

    @cached_property
    def deletecontainerrecipe(self) -> Deletecontainerrecipe:
        return Deletecontainerrecipe(self._raw_client, self._server, self._auth)

    @cached_property
    def deletedistributionconfiguration(self) -> Deletedistributionconfiguration:
        return Deletedistributionconfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def deleteimage(self) -> Deleteimage:
        return Deleteimage(self._raw_client, self._server, self._auth)

    @cached_property
    def deleteimagepipeline(self) -> Deleteimagepipeline:
        return Deleteimagepipeline(self._raw_client, self._server, self._auth)

    @cached_property
    def deleteimagerecipe(self) -> Deleteimagerecipe:
        return Deleteimagerecipe(self._raw_client, self._server, self._auth)

    @cached_property
    def deleteinfrastructureconfiguration(self) -> Deleteinfrastructureconfiguration:
        return Deleteinfrastructureconfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def get_component(self) -> GetComponent:
        return GetComponent(self._raw_client, self._server, self._auth)

    @cached_property
    def getcomponentpolicy(self) -> Getcomponentpolicy:
        return Getcomponentpolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def getcontainerrecipe(self) -> Getcontainerrecipe:
        return Getcontainerrecipe(self._raw_client, self._server, self._auth)

    @cached_property
    def getcontainerrecipepolicy(self) -> Getcontainerrecipepolicy:
        return Getcontainerrecipepolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def getdistributionconfiguration(self) -> Getdistributionconfiguration:
        return Getdistributionconfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def getimage(self) -> Getimage:
        return Getimage(self._raw_client, self._server, self._auth)

    @cached_property
    def getimagepipeline(self) -> Getimagepipeline:
        return Getimagepipeline(self._raw_client, self._server, self._auth)

    @cached_property
    def getimagepolicy(self) -> Getimagepolicy:
        return Getimagepolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def getimagerecipe(self) -> Getimagerecipe:
        return Getimagerecipe(self._raw_client, self._server, self._auth)

    @cached_property
    def getimagerecipepolicy(self) -> Getimagerecipepolicy:
        return Getimagerecipepolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def getinfrastructureconfiguration(self) -> Getinfrastructureconfiguration:
        return Getinfrastructureconfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def getworkflowexecution(self) -> Getworkflowexecution:
        return Getworkflowexecution(self._raw_client, self._server, self._auth)

    @cached_property
    def getworkflowstepexecution(self) -> Getworkflowstepexecution:
        return Getworkflowstepexecution(self._raw_client, self._server, self._auth)

    @cached_property
    def importcomponent(self) -> Importcomponent:
        return Importcomponent(self._raw_client, self._server, self._auth)

    @cached_property
    def importvmimage(self) -> Importvmimage:
        return Importvmimage(self._raw_client, self._server, self._auth)

    @cached_property
    def list_components(self) -> ListComponents:
        return ListComponents(self._raw_client, self._server, self._auth)

    @cached_property
    def list_images(self) -> ListImages:
        return ListImages(self._raw_client, self._server, self._auth)

    @cached_property
    def listcomponentbuildversions(self) -> Listcomponentbuildversions:
        return Listcomponentbuildversions(self._raw_client, self._server, self._auth)

    @cached_property
    def listcontainerrecipes(self) -> Listcontainerrecipes:
        return Listcontainerrecipes(self._raw_client, self._server, self._auth)

    @cached_property
    def listdistributionconfigurations(self) -> Listdistributionconfigurations:
        return Listdistributionconfigurations(self._raw_client, self._server, self._auth)

    @cached_property
    def listimagebuildversions(self) -> Listimagebuildversions:
        return Listimagebuildversions(self._raw_client, self._server, self._auth)

    @cached_property
    def listimagepackages(self) -> Listimagepackages:
        return Listimagepackages(self._raw_client, self._server, self._auth)

    @cached_property
    def listimagepipelineimages(self) -> Listimagepipelineimages:
        return Listimagepipelineimages(self._raw_client, self._server, self._auth)

    @cached_property
    def listimagepipelines(self) -> Listimagepipelines:
        return Listimagepipelines(self._raw_client, self._server, self._auth)

    @cached_property
    def listimagerecipes(self) -> Listimagerecipes:
        return Listimagerecipes(self._raw_client, self._server, self._auth)

    @cached_property
    def listimagescanfindingaggregations(self) -> Listimagescanfindingaggregations:
        return Listimagescanfindingaggregations(self._raw_client, self._server, self._auth)

    @cached_property
    def listimagescanfindings(self) -> Listimagescanfindings:
        return Listimagescanfindings(self._raw_client, self._server, self._auth)

    @cached_property
    def listinfrastructureconfigurations(self) -> Listinfrastructureconfigurations:
        return Listinfrastructureconfigurations(self._raw_client, self._server, self._auth)

    @cached_property
    def listworkflowexecutions(self) -> Listworkflowexecutions:
        return Listworkflowexecutions(self._raw_client, self._server, self._auth)

    @cached_property
    def listworkflowstepexecutions(self) -> Listworkflowstepexecutions:
        return Listworkflowstepexecutions(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def putcomponentpolicy(self) -> Putcomponentpolicy:
        return Putcomponentpolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def putcontainerrecipepolicy(self) -> Putcontainerrecipepolicy:
        return Putcontainerrecipepolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def putimagepolicy(self) -> Putimagepolicy:
        return Putimagepolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def putimagerecipepolicy(self) -> Putimagerecipepolicy:
        return Putimagerecipepolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def startimagepipelineexecution(self) -> Startimagepipelineexecution:
        return Startimagepipelineexecution(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> Tags:
        return Tags(self._raw_client, self._server, self._auth)

    @cached_property
    def updatedistributionconfiguration(self) -> Updatedistributionconfiguration:
        return Updatedistributionconfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def updateimagepipeline(self) -> Updateimagepipeline:
        return Updateimagepipeline(self._raw_client, self._server, self._auth)

    @cached_property
    def updateinfrastructureconfiguration(self) -> Updateinfrastructureconfiguration:
        return Updateinfrastructureconfiguration(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonEc2ImageBuilderClient

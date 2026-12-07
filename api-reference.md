# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonEc2ImageBuilderClient](amazon_ec2_image_builder/client.py)

## Cancelimagecreation

> Source: [Cancelimagecreation](amazon_ec2_image_builder/apis/cancelimagecreation.py)

<details>
<summary><code>def cancel_image_creation(*, body: CancelImageCreationRequest | CancelImageCreationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CancelImageCreationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels the creation of an image. This operation can only be used on images in a non-terminal state. Cancellation is asynchronous: the request returns immediately, then Image Builder stops the running build and moves the image to the CANCELLED state. Output resources that the build already created, such as AMIs and snapshots, aren't removed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.cancelimagecreation.cancel_image_creation(
        body=CancelImageCreationRequest(
            image_build_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1",
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE77777",
        ),
    )
    # TODO: Handle 'response' of type CancelImageCreationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelImageCreationErrorBody
```

**Async**

```python
try:
    response = await async_client.cancelimagecreation.cancel_image_creation(
        body=CancelImageCreationRequest(
            image_build_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1",
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE77777",
        ),
    )
    # TODO: Handle 'response' of type CancelImageCreationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelImageCreationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CancelImageCreationRequest](amazon_ec2_image_builder/models/cancel_image_creation_request.py) \| [CancelImageCreationRequestDict](amazon_ec2_image_builder/models/cancel_image_creation_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CancelImageCreationResponse](amazon_ec2_image_builder/models/cancel_image_creation_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[CancelImageCreationErrorBody](amazon_ec2_image_builder/errors/cancel_image_creation_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CreateImage

> Source: [CreateImage](amazon_ec2_image_builder/apis/create_image.py)

<details>
<summary><code>def create_image(*, body: CreateImageRequest | CreateImageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateImageResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new image along with all configured output resources defined in the distribution configuration. You must specify exactly one recipe for your image, using either a containerRecipeArn or an imageRecipeArn. The response returns as soon as Image Builder creates the new image resource. The image build process runs asynchronously. To check its progress, call GetImage and check the image status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.create_image.create_image(
        body=CreateImageRequest(
            image_recipe_arn="arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0",
            infrastructure_configuration_arn="arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure",
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLEeeeee",
        ),
    )
    # TODO: Handle 'response' of type CreateImageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateImageErrorBody
```

**Async**

```python
try:
    response = await async_client.create_image.create_image(
        body=CreateImageRequest(
            image_recipe_arn="arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0",
            infrastructure_configuration_arn="arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure",
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLEeeeee",
        ),
    )
    # TODO: Handle 'response' of type CreateImageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateImageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateImageRequest](amazon_ec2_image_builder/models/create_image_request.py) \| [CreateImageRequestDict](amazon_ec2_image_builder/models/create_image_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateImageResponse](amazon_ec2_image_builder/models/create_image_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[CreateImageErrorBody](amazon_ec2_image_builder/errors/create_image_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_ec2_image_builder/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Createcomponent

> Source: [Createcomponent](amazon_ec2_image_builder/apis/createcomponent.py)

<details>
<summary><code>def create_component(*, body: CreateComponentRequest | CreateComponentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateComponentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new component that can be used to build, validate, test, and assess your image. The component is based on a YAML document that you specify using exactly one of the following methods: Inline, using the data property in the request body. A URL that points to a YAML document file stored in Amazon S3, using the uri property in the request body. Image Builder determines the component type from the document. If the document contains a single phase named test, the component type is TEST. Otherwise, the component type is BUILD.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.createcomponent.create_component(
        body=CreateComponentRequest(
            name="my-example-parameterized-component",
            semantic_version="1.0.0",
            description="Installs a configurable version of my application",
            platform=Platform.LINUX,
            uri="s3://amzn-s3-demo-bucket/components/install-my-app.yaml",
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE10101",
        ),
    )
    # TODO: Handle 'response' of type CreateComponentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateComponentErrorBody
```

**Async**

```python
try:
    response = await async_client.createcomponent.create_component(
        body=CreateComponentRequest(
            name="my-example-parameterized-component",
            semantic_version="1.0.0",
            description="Installs a configurable version of my application",
            platform=Platform.LINUX,
            uri="s3://amzn-s3-demo-bucket/components/install-my-app.yaml",
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE10101",
        ),
    )
    # TODO: Handle 'response' of type CreateComponentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateComponentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateComponentRequest](amazon_ec2_image_builder/models/create_component_request.py) \| [CreateComponentRequestDict](amazon_ec2_image_builder/models/create_component_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateComponentResponse](amazon_ec2_image_builder/models/create_component_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[CreateComponentErrorBody](amazon_ec2_image_builder/errors/create_component_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_ec2_image_builder/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 412 | <code>[DryRunOperationException](amazon_ec2_image_builder/models/dry_run_operation_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Createcontainerrecipe

> Source: [Createcontainerrecipe](amazon_ec2_image_builder/apis/createcontainerrecipe.py)

<details>
<summary><code>def create_container_recipe(*, body: CreateContainerRecipeRequest | CreateContainerRecipeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateContainerRecipeResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new container recipe. Container recipes define how images are configured, tested, and assessed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.createcontainerrecipe.create_container_recipe(
        body=CreateContainerRecipeRequest(
            name="my-example-container-recipe",
            description="A container recipe that builds on an ECS-optimized instance image with a larger build volume",
            semantic_version="1.1.0",
            components=[
                ComponentConfiguration(
                    component_arn="arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-container-component/1.0.0/1",
                ),
            ],
            instance_configuration=InstanceConfiguration(
                image="ami-1234567890abcdef0",
                block_device_mappings=[
                    InstanceBlockDeviceMapping(
                        device_name="/dev/xvda",
                        ebs=EbsInstanceBlockDeviceSpecification(
                            delete_on_termination=True, volume_size=40, volume_type=VolumeType.GP3
                        ),
                    ),
                ],
            ),
            dockerfile_template_data="FROM {{{ imagebuilder:parentImage }}}\n{{{ imagebuilder:environments }}}\n{{{ imagebuilder:components }}}\n",
            parent_image="amazonlinux:latest",
            target_repository=TargetContainerRepository(repository_name="my-example-container-repo"),
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE40404",
        ),
    )
    # TODO: Handle 'response' of type CreateContainerRecipeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateContainerRecipeErrorBody
```

**Async**

```python
try:
    response = await async_client.createcontainerrecipe.create_container_recipe(
        body=CreateContainerRecipeRequest(
            name="my-example-container-recipe",
            description="A container recipe that builds on an ECS-optimized instance image with a larger build volume",
            semantic_version="1.1.0",
            components=[
                ComponentConfiguration(
                    component_arn="arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-container-component/1.0.0/1",
                ),
            ],
            instance_configuration=InstanceConfiguration(
                image="ami-1234567890abcdef0",
                block_device_mappings=[
                    InstanceBlockDeviceMapping(
                        device_name="/dev/xvda",
                        ebs=EbsInstanceBlockDeviceSpecification(
                            delete_on_termination=True, volume_size=40, volume_type=VolumeType.GP3
                        ),
                    ),
                ],
            ),
            dockerfile_template_data="FROM {{{ imagebuilder:parentImage }}}\n{{{ imagebuilder:environments }}}\n{{{ imagebuilder:components }}}\n",
            parent_image="amazonlinux:latest",
            target_repository=TargetContainerRepository(repository_name="my-example-container-repo"),
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE40404",
        ),
    )
    # TODO: Handle 'response' of type CreateContainerRecipeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateContainerRecipeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateContainerRecipeRequest](amazon_ec2_image_builder/models/create_container_recipe_request.py) \| [CreateContainerRecipeRequestDict](amazon_ec2_image_builder/models/create_container_recipe_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateContainerRecipeResponse](amazon_ec2_image_builder/models/create_container_recipe_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[CreateContainerRecipeErrorBody](amazon_ec2_image_builder/errors/create_container_recipe_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_ec2_image_builder/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 412 | <code>[DryRunOperationException](amazon_ec2_image_builder/models/dry_run_operation_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Createdistributionconfiguration

> Source: [Createdistributionconfiguration](amazon_ec2_image_builder/apis/createdistributionconfiguration.py)

<details>
<summary><code>def create_distribution_configuration(*, body: CreateDistributionConfigurationRequest | CreateDistributionConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateDistributionConfigurationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new distribution configuration. Distribution configurations define and configure the outputs for your images, including the target Regions, accounts, and settings for each Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.createdistributionconfiguration.create_distribution_configuration(
        body=CreateDistributionConfigurationRequest(
            name="my-example-distribution",
            description="Copies the output AMI to a second Region",
            distributions=[
                Distribution(
                    region="us-west-2",
                    ami_distribution_configuration=AmiDistributionConfiguration(
                        name="my-example-image-{{ imagebuilder:buildDate }}"
                    ),
                ),
                Distribution(
                    region="us-east-1",
                    ami_distribution_configuration=AmiDistributionConfiguration(
                        name="my-example-image-{{ imagebuilder:buildDate }}"
                    ),
                ),
            ],
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
        ),
    )
    # TODO: Handle 'response' of type CreateDistributionConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDistributionConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.createdistributionconfiguration.create_distribution_configuration(
        body=CreateDistributionConfigurationRequest(
            name="my-example-distribution",
            description="Copies the output AMI to a second Region",
            distributions=[
                Distribution(
                    region="us-west-2",
                    ami_distribution_configuration=AmiDistributionConfiguration(
                        name="my-example-image-{{ imagebuilder:buildDate }}"
                    ),
                ),
                Distribution(
                    region="us-east-1",
                    ami_distribution_configuration=AmiDistributionConfiguration(
                        name="my-example-image-{{ imagebuilder:buildDate }}"
                    ),
                ),
            ],
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
        ),
    )
    # TODO: Handle 'response' of type CreateDistributionConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDistributionConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateDistributionConfigurationRequest](amazon_ec2_image_builder/models/create_distribution_configuration_request.py) \| [CreateDistributionConfigurationRequestDict](amazon_ec2_image_builder/models/create_distribution_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateDistributionConfigurationResponse](amazon_ec2_image_builder/models/create_distribution_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[CreateDistributionConfigurationErrorBody](amazon_ec2_image_builder/errors/create_distribution_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_ec2_image_builder/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 412 | <code>[DryRunOperationException](amazon_ec2_image_builder/models/dry_run_operation_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Createimagepipeline

> Source: [Createimagepipeline](amazon_ec2_image_builder/apis/createimagepipeline.py)

<details>
<summary><code>def create_image_pipeline(*, body: CreateImagePipelineRequest | CreateImagePipelineRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateImagePipelineResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new image pipeline. Use image pipelines to automate the creation and distribution of images. You must specify exactly one recipe for the pipeline, using either a containerRecipeArn or an imageRecipeArn.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.createimagepipeline.create_image_pipeline(
        body=CreateImagePipelineRequest(
            name="my-example-pipeline",
            description="Builds a new version of my image every Sunday",
            image_recipe_arn="arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0",
            infrastructure_configuration_arn="arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure",
            distribution_configuration_arn="arn:aws:imagebuilder:us-west-2:111122223333:distribution-configuration/my-example-distribution",
            schedule=Schedule(
                schedule_expression="cron(0 9 ? * SUN *)",
                pipeline_execution_start_condition=PipelineExecutionStartCondition.EXPRESSION_MATCH_AND_DEPENDENCY_UPDATES_AVAILABLE,
            ),
            status=Status.ENABLED,
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE55555",
        ),
    )
    # TODO: Handle 'response' of type CreateImagePipelineResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateImagePipelineErrorBody
```

**Async**

```python
try:
    response = await async_client.createimagepipeline.create_image_pipeline(
        body=CreateImagePipelineRequest(
            name="my-example-pipeline",
            description="Builds a new version of my image every Sunday",
            image_recipe_arn="arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0",
            infrastructure_configuration_arn="arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure",
            distribution_configuration_arn="arn:aws:imagebuilder:us-west-2:111122223333:distribution-configuration/my-example-distribution",
            schedule=Schedule(
                schedule_expression="cron(0 9 ? * SUN *)",
                pipeline_execution_start_condition=PipelineExecutionStartCondition.EXPRESSION_MATCH_AND_DEPENDENCY_UPDATES_AVAILABLE,
            ),
            status=Status.ENABLED,
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE55555",
        ),
    )
    # TODO: Handle 'response' of type CreateImagePipelineResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateImagePipelineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateImagePipelineRequest](amazon_ec2_image_builder/models/create_image_pipeline_request.py) \| [CreateImagePipelineRequestDict](amazon_ec2_image_builder/models/create_image_pipeline_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateImagePipelineResponse](amazon_ec2_image_builder/models/create_image_pipeline_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[CreateImagePipelineErrorBody](amazon_ec2_image_builder/errors/create_image_pipeline_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_ec2_image_builder/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 412 | <code>[DryRunOperationException](amazon_ec2_image_builder/models/dry_run_operation_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Createimagerecipe

> Source: [Createimagerecipe](amazon_ec2_image_builder/apis/createimagerecipe.py)

<details>
<summary><code>def create_image_recipe(*, body: CreateImageRecipeRequest | CreateImageRecipeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateImageRecipeResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new image recipe. Image recipes define how images are configured, tested, and assessed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.createimagerecipe.create_image_recipe(
        body=CreateImageRecipeRequest(
            name="my-example-recipe",
            description="An image recipe that installs my application on Amazon Linux 2023",
            semantic_version="1.0.0",
            components=[
                ComponentConfiguration(
                    component_arn="arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-component/1.0.0/1"
                ),
            ],
            parent_image="arn:aws:imagebuilder:us-west-2:aws:image/amazon-linux-2023-x86/x.x.x",
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        ),
    )
    # TODO: Handle 'response' of type CreateImageRecipeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateImageRecipeErrorBody
```

**Async**

```python
try:
    response = await async_client.createimagerecipe.create_image_recipe(
        body=CreateImageRecipeRequest(
            name="my-example-recipe",
            description="An image recipe that installs my application on Amazon Linux 2023",
            semantic_version="1.0.0",
            components=[
                ComponentConfiguration(
                    component_arn="arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-component/1.0.0/1"
                ),
            ],
            parent_image="arn:aws:imagebuilder:us-west-2:aws:image/amazon-linux-2023-x86/x.x.x",
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        ),
    )
    # TODO: Handle 'response' of type CreateImageRecipeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateImageRecipeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateImageRecipeRequest](amazon_ec2_image_builder/models/create_image_recipe_request.py) \| [CreateImageRecipeRequestDict](amazon_ec2_image_builder/models/create_image_recipe_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateImageRecipeResponse](amazon_ec2_image_builder/models/create_image_recipe_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[CreateImageRecipeErrorBody](amazon_ec2_image_builder/errors/create_image_recipe_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_ec2_image_builder/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 412 | <code>[DryRunOperationException](amazon_ec2_image_builder/models/dry_run_operation_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Createinfrastructureconfiguration

> Source: [Createinfrastructureconfiguration](amazon_ec2_image_builder/apis/createinfrastructureconfiguration.py)

<details>
<summary><code>def create_infrastructure_configuration(*, body: CreateInfrastructureConfigurationRequest | CreateInfrastructureConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateInfrastructureConfigurationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new infrastructure configuration. An infrastructure configuration defines the environment in which your image will be built and tested.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.createinfrastructureconfiguration.create_infrastructure_configuration(
        body=CreateInfrastructureConfigurationRequest(
            name="my-example-infrastructure",
            description="An infrastructure configuration for Amazon Linux builds",
            instance_types=["t3.medium", "t3.large"],
            instance_profile_name="EC2InstanceProfileForImageBuilder",
            terminate_instance_on_failure=True,
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
        ),
    )
    # TODO: Handle 'response' of type CreateInfrastructureConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateInfrastructureConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.createinfrastructureconfiguration.create_infrastructure_configuration(
        body=CreateInfrastructureConfigurationRequest(
            name="my-example-infrastructure",
            description="An infrastructure configuration for Amazon Linux builds",
            instance_types=["t3.medium", "t3.large"],
            instance_profile_name="EC2InstanceProfileForImageBuilder",
            terminate_instance_on_failure=True,
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
        ),
    )
    # TODO: Handle 'response' of type CreateInfrastructureConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateInfrastructureConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateInfrastructureConfigurationRequest](amazon_ec2_image_builder/models/create_infrastructure_configuration_request.py) \| [CreateInfrastructureConfigurationRequestDict](amazon_ec2_image_builder/models/create_infrastructure_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateInfrastructureConfigurationResponse](amazon_ec2_image_builder/models/create_infrastructure_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[CreateInfrastructureConfigurationErrorBody](amazon_ec2_image_builder/errors/create_infrastructure_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_ec2_image_builder/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 412 | <code>[DryRunOperationException](amazon_ec2_image_builder/models/dry_run_operation_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Deletecomponent

> Source: [Deletecomponent](amazon_ec2_image_builder/apis/deletecomponent.py)

<details>
<summary><code>def delete_component(component_build_version_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteComponentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a component build version. The request fails with ResourceDependencyException if an image recipe or container recipe references this component version. It also fails if the component build version is shared with other accounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deletecomponent.delete_component("some example string")
    # TODO: Handle 'response' of type DeleteComponentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteComponentErrorBody
```

**Async**

```python
try:
    response = await async_client.deletecomponent.delete_component("some example string")
    # TODO: Handle 'response' of type DeleteComponentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteComponentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>component_build_version_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the component build version to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteComponentResponse](amazon_ec2_image_builder/models/delete_component_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[DeleteComponentErrorBody](amazon_ec2_image_builder/errors/delete_component_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Deletecontainerrecipe

> Source: [Deletecontainerrecipe](amazon_ec2_image_builder/apis/deletecontainerrecipe.py)

<details>
<summary><code>def delete_container_recipe(container_recipe_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteContainerRecipeResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a container recipe. The request fails with ResourceDependencyException if the recipe is shared with other accounts, or if an image pipeline references it.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deletecontainerrecipe.delete_container_recipe("some example string")
    # TODO: Handle 'response' of type DeleteContainerRecipeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteContainerRecipeErrorBody
```

**Async**

```python
try:
    response = await async_client.deletecontainerrecipe.delete_container_recipe("some example string")
    # TODO: Handle 'response' of type DeleteContainerRecipeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteContainerRecipeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>container_recipe_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the container recipe to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteContainerRecipeResponse](amazon_ec2_image_builder/models/delete_container_recipe_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[DeleteContainerRecipeErrorBody](amazon_ec2_image_builder/errors/delete_container_recipe_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Deletedistributionconfiguration

> Source: [Deletedistributionconfiguration](amazon_ec2_image_builder/apis/deletedistributionconfiguration.py)

<details>
<summary><code>def delete_distribution_configuration(distribution_configuration_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteDistributionConfigurationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a distribution configuration. You can't delete a configuration that an image pipeline still references. The request fails with ResourceDependencyException. Update or delete the referencing pipelines first.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deletedistributionconfiguration.delete_distribution_configuration("some example string")
    # TODO: Handle 'response' of type DeleteDistributionConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDistributionConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.deletedistributionconfiguration.delete_distribution_configuration(
        "some example string"
    )
    # TODO: Handle 'response' of type DeleteDistributionConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDistributionConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>distribution_configuration_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the distribution configuration to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteDistributionConfigurationResponse](amazon_ec2_image_builder/models/delete_distribution_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[DeleteDistributionConfigurationErrorBody](amazon_ec2_image_builder/errors/delete_distribution_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Deleteimage

> Source: [Deleteimage](amazon_ec2_image_builder/apis/deleteimage.py)

<details>
<summary><code>def delete_image(image_build_version_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteImageResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an Image Builder image resource. This does not delete any EC2 AMIs or ECR container images that are created during the image build process. You must clean those up separately, using the appropriate Amazon EC2 or Amazon ECR console actions, or API or CLI commands. The request fails with ResourceDependencyException if the image is shared with other accounts, or if other resources depend on it. It also fails while the image build is still running. Cancel an in-progress build with CancelImageCreation before you delete the image. To deregister an EC2 Linux AMI, see Deregister your Linux AMI in the Amazon EC2 User Guide . To deregister an EC2 Windows AMI, see Deregister your Windows AMI in the Amazon EC2 Windows Guide . To delete a container image from Amazon ECR, see Deleting an image in the Amazon ECR User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deleteimage.delete_image("some example string")
    # TODO: Handle 'response' of type DeleteImageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteImageErrorBody
```

**Async**

```python
try:
    response = await async_client.deleteimage.delete_image("some example string")
    # TODO: Handle 'response' of type DeleteImageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteImageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>image_build_version_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the Image Builder image resource to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteImageResponse](amazon_ec2_image_builder/models/delete_image_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[DeleteImageErrorBody](amazon_ec2_image_builder/errors/delete_image_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Deleteimagepipeline

> Source: [Deleteimagepipeline](amazon_ec2_image_builder/apis/deleteimagepipeline.py)

<details>
<summary><code>def delete_image_pipeline(image_pipeline_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteImagePipelineResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an image pipeline. Images that the pipeline created aren't deleted - remove those separately with DeleteImage. You can delete a pipeline while a build that it started is still running. The build continues independently.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deleteimagepipeline.delete_image_pipeline("some example string")
    # TODO: Handle 'response' of type DeleteImagePipelineResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteImagePipelineErrorBody
```

**Async**

```python
try:
    response = await async_client.deleteimagepipeline.delete_image_pipeline("some example string")
    # TODO: Handle 'response' of type DeleteImagePipelineResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteImagePipelineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>image_pipeline_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the image pipeline to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteImagePipelineResponse](amazon_ec2_image_builder/models/delete_image_pipeline_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[DeleteImagePipelineErrorBody](amazon_ec2_image_builder/errors/delete_image_pipeline_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Deleteimagerecipe

> Source: [Deleteimagerecipe](amazon_ec2_image_builder/apis/deleteimagerecipe.py)

<details>
<summary><code>def delete_image_recipe(image_recipe_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteImageRecipeResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an image recipe.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deleteimagerecipe.delete_image_recipe("some example string")
    # TODO: Handle 'response' of type DeleteImageRecipeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteImageRecipeErrorBody
```

**Async**

```python
try:
    response = await async_client.deleteimagerecipe.delete_image_recipe("some example string")
    # TODO: Handle 'response' of type DeleteImageRecipeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteImageRecipeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>image_recipe_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the image recipe to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteImageRecipeResponse](amazon_ec2_image_builder/models/delete_image_recipe_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[DeleteImageRecipeErrorBody](amazon_ec2_image_builder/errors/delete_image_recipe_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Deleteinfrastructureconfiguration

> Source: [Deleteinfrastructureconfiguration](amazon_ec2_image_builder/apis/deleteinfrastructureconfiguration.py)

<details>
<summary><code>def delete_infrastructure_configuration(infrastructure_configuration_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteInfrastructureConfigurationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an infrastructure configuration. You can't delete a configuration that an image pipeline still references. The request fails with ResourceDependencyException. Update or delete the referencing pipelines first.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deleteinfrastructureconfiguration.delete_infrastructure_configuration("some example string")
    # TODO: Handle 'response' of type DeleteInfrastructureConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteInfrastructureConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.deleteinfrastructureconfiguration.delete_infrastructure_configuration(
        "some example string"
    )
    # TODO: Handle 'response' of type DeleteInfrastructureConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteInfrastructureConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>infrastructure_configuration_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the infrastructure configuration to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteInfrastructureConfigurationResponse](amazon_ec2_image_builder/models/delete_infrastructure_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[DeleteInfrastructureConfigurationErrorBody](amazon_ec2_image_builder/errors/delete_infrastructure_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## GetComponent

> Source: [GetComponent](amazon_ec2_image_builder/apis/get_component.py)

<details>
<summary><code>def get_component(component_build_version_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> GetComponentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a component object.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.get_component.get_component("some example string")
    # TODO: Handle 'response' of type GetComponentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetComponentErrorBody
```

**Async**

```python
try:
    response = await async_client.get_component.get_component("some example string")
    # TODO: Handle 'response' of type GetComponentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetComponentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>component_build_version_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the component that you want to get. You can specify a build version ARN, or a component version ARN. The version can use the x wildcard in trailing positions, for example 1.0.x or 1.x.x. Version ARNs resolve to the latest available matching component build version. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetComponentResponse](amazon_ec2_image_builder/models/get_component_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[GetComponentErrorBody](amazon_ec2_image_builder/errors/get_component_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Getcomponentpolicy

> Source: [Getcomponentpolicy](amazon_ec2_image_builder/apis/getcomponentpolicy.py)

<details>
<summary><code>def get_component_policy(component_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> GetComponentPolicyResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a component policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.getcomponentpolicy.get_component_policy("some example string")
    # TODO: Handle 'response' of type GetComponentPolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetComponentPolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.getcomponentpolicy.get_component_policy("some example string")
    # TODO: Handle 'response' of type GetComponentPolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetComponentPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>component_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the component whose policy you want to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetComponentPolicyResponse](amazon_ec2_image_builder/models/get_component_policy_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[GetComponentPolicyErrorBody](amazon_ec2_image_builder/errors/get_component_policy_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidRequestException](amazon_ec2_image_builder/models/invalid_request_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_ec2_image_builder/models/resource_not_found_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Getcontainerrecipe

> Source: [Getcontainerrecipe](amazon_ec2_image_builder/apis/getcontainerrecipe.py)

<details>
<summary><code>def get_container_recipe(container_recipe_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> GetContainerRecipeResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a container recipe.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.getcontainerrecipe.get_container_recipe("some example string")
    # TODO: Handle 'response' of type GetContainerRecipeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContainerRecipeErrorBody
```

**Async**

```python
try:
    response = await async_client.getcontainerrecipe.get_container_recipe("some example string")
    # TODO: Handle 'response' of type GetContainerRecipeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContainerRecipeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>container_recipe_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the container recipe to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetContainerRecipeResponse](amazon_ec2_image_builder/models/get_container_recipe_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[GetContainerRecipeErrorBody](amazon_ec2_image_builder/errors/get_container_recipe_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Getcontainerrecipepolicy

> Source: [Getcontainerrecipepolicy](amazon_ec2_image_builder/apis/getcontainerrecipepolicy.py)

<details>
<summary><code>def get_container_recipe_policy(container_recipe_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> GetContainerRecipePolicyResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the policy for a container recipe.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.getcontainerrecipepolicy.get_container_recipe_policy("some example string")
    # TODO: Handle 'response' of type GetContainerRecipePolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContainerRecipePolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.getcontainerrecipepolicy.get_container_recipe_policy("some example string")
    # TODO: Handle 'response' of type GetContainerRecipePolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContainerRecipePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>container_recipe_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the container recipe for the policy being requested. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetContainerRecipePolicyResponse](amazon_ec2_image_builder/models/get_container_recipe_policy_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[GetContainerRecipePolicyErrorBody](amazon_ec2_image_builder/errors/get_container_recipe_policy_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidRequestException](amazon_ec2_image_builder/models/invalid_request_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_ec2_image_builder/models/resource_not_found_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Getdistributionconfiguration

> Source: [Getdistributionconfiguration](amazon_ec2_image_builder/apis/getdistributionconfiguration.py)

<details>
<summary><code>def get_distribution_configuration(distribution_configuration_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> GetDistributionConfigurationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a distribution configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.getdistributionconfiguration.get_distribution_configuration("some example string")
    # TODO: Handle 'response' of type GetDistributionConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDistributionConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.getdistributionconfiguration.get_distribution_configuration("some example string")
    # TODO: Handle 'response' of type GetDistributionConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDistributionConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>distribution_configuration_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the distribution configuration that you want to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetDistributionConfigurationResponse](amazon_ec2_image_builder/models/get_distribution_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[GetDistributionConfigurationErrorBody](amazon_ec2_image_builder/errors/get_distribution_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Getimage

> Source: [Getimage](amazon_ec2_image_builder/apis/getimage.py)

<details>
<summary><code>def get_image(image_build_version_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> GetImageResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves an image.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.getimage.get_image("some example string")
    # TODO: Handle 'response' of type GetImageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetImageErrorBody
```

**Async**

```python
try:
    response = await async_client.getimage.get_image("some example string")
    # TODO: Handle 'response' of type GetImageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetImageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>image_build_version_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the image that you want to get. You can specify a full build version ARN, or a version ARN with or without wildcards (x.x.x, 1.x.x, or 1.0.x). A version or wildcard ARN resolves to the latest matching build version that has reached AVAILABLE status. Builds that were later deprecated, disabled, or deleted don't resolve. To get an image in any other state, such as a failed or in-progress build, specify the full build version ARN. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetImageResponse](amazon_ec2_image_builder/models/get_image_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[GetImageErrorBody](amazon_ec2_image_builder/errors/get_image_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Getimagepipeline

> Source: [Getimagepipeline](amazon_ec2_image_builder/apis/getimagepipeline.py)

<details>
<summary><code>def get_image_pipeline(image_pipeline_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> GetImagePipelineResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves an image pipeline.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.getimagepipeline.get_image_pipeline("some example string")
    # TODO: Handle 'response' of type GetImagePipelineResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetImagePipelineErrorBody
```

**Async**

```python
try:
    response = await async_client.getimagepipeline.get_image_pipeline("some example string")
    # TODO: Handle 'response' of type GetImagePipelineResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetImagePipelineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>image_pipeline_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the image pipeline that you want to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetImagePipelineResponse](amazon_ec2_image_builder/models/get_image_pipeline_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[GetImagePipelineErrorBody](amazon_ec2_image_builder/errors/get_image_pipeline_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Getimagepolicy

> Source: [Getimagepolicy](amazon_ec2_image_builder/apis/getimagepolicy.py)

<details>
<summary><code>def get_image_policy(image_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> GetImagePolicyResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves an image policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.getimagepolicy.get_image_policy("some example string")
    # TODO: Handle 'response' of type GetImagePolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetImagePolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.getimagepolicy.get_image_policy("some example string")
    # TODO: Handle 'response' of type GetImagePolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetImagePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>image_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the image whose policy you want to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetImagePolicyResponse](amazon_ec2_image_builder/models/get_image_policy_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[GetImagePolicyErrorBody](amazon_ec2_image_builder/errors/get_image_policy_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidRequestException](amazon_ec2_image_builder/models/invalid_request_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_ec2_image_builder/models/resource_not_found_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Getimagerecipe

> Source: [Getimagerecipe](amazon_ec2_image_builder/apis/getimagerecipe.py)

<details>
<summary><code>def get_image_recipe(image_recipe_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> GetImageRecipeResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves an image recipe.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.getimagerecipe.get_image_recipe("some example string")
    # TODO: Handle 'response' of type GetImageRecipeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetImageRecipeErrorBody
```

**Async**

```python
try:
    response = await async_client.getimagerecipe.get_image_recipe("some example string")
    # TODO: Handle 'response' of type GetImageRecipeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetImageRecipeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>image_recipe_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the image recipe that you want to retrieve. You can use the x wildcard in trailing version positions to retrieve the latest matching version, for example x.x.x or 1.x.x. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetImageRecipeResponse](amazon_ec2_image_builder/models/get_image_recipe_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[GetImageRecipeErrorBody](amazon_ec2_image_builder/errors/get_image_recipe_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Getimagerecipepolicy

> Source: [Getimagerecipepolicy](amazon_ec2_image_builder/apis/getimagerecipepolicy.py)

<details>
<summary><code>def get_image_recipe_policy(image_recipe_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> GetImageRecipePolicyResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves an image recipe policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.getimagerecipepolicy.get_image_recipe_policy("some example string")
    # TODO: Handle 'response' of type GetImageRecipePolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetImageRecipePolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.getimagerecipepolicy.get_image_recipe_policy("some example string")
    # TODO: Handle 'response' of type GetImageRecipePolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetImageRecipePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>image_recipe_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the image recipe whose policy you want to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetImageRecipePolicyResponse](amazon_ec2_image_builder/models/get_image_recipe_policy_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[GetImageRecipePolicyErrorBody](amazon_ec2_image_builder/errors/get_image_recipe_policy_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidRequestException](amazon_ec2_image_builder/models/invalid_request_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_ec2_image_builder/models/resource_not_found_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Getinfrastructureconfiguration

> Source: [Getinfrastructureconfiguration](amazon_ec2_image_builder/apis/getinfrastructureconfiguration.py)

<details>
<summary><code>def get_infrastructure_configuration(infrastructure_configuration_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> GetInfrastructureConfigurationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves an infrastructure configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.getinfrastructureconfiguration.get_infrastructure_configuration("some example string")
    # TODO: Handle 'response' of type GetInfrastructureConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInfrastructureConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.getinfrastructureconfiguration.get_infrastructure_configuration("some example string")
    # TODO: Handle 'response' of type GetInfrastructureConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInfrastructureConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>infrastructure_configuration_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the infrastructure configuration that you want to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetInfrastructureConfigurationResponse](amazon_ec2_image_builder/models/get_infrastructure_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[GetInfrastructureConfigurationErrorBody](amazon_ec2_image_builder/errors/get_infrastructure_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Getworkflowexecution

> Source: [Getworkflowexecution](amazon_ec2_image_builder/apis/getworkflowexecution.py)

<details>
<summary><code>def get_workflow_execution(workflow_execution_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetWorkflowExecutionResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves runtime information for a specific runtime instance of the workflow.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.getworkflowexecution.get_workflow_execution("some example string")
    # TODO: Handle 'response' of type GetWorkflowExecutionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetWorkflowExecutionErrorBody
```

**Async**

```python
try:
    response = await async_client.getworkflowexecution.get_workflow_execution("some example string")
    # TODO: Handle 'response' of type GetWorkflowExecutionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetWorkflowExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_execution_id</code> | <code>str</code> | Use the unique identifier for a runtime instance of the workflow to get runtime details. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetWorkflowExecutionResponse](amazon_ec2_image_builder/models/get_workflow_execution_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[GetWorkflowExecutionErrorBody](amazon_ec2_image_builder/errors/get_workflow_execution_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Getworkflowstepexecution

> Source: [Getworkflowstepexecution](amazon_ec2_image_builder/apis/getworkflowstepexecution.py)

<details>
<summary><code>def get_workflow_step_execution(step_execution_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetWorkflowStepExecutionResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves runtime information for a specific runtime instance of the workflow step.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.getworkflowstepexecution.get_workflow_step_execution("some example string")
    # TODO: Handle 'response' of type GetWorkflowStepExecutionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetWorkflowStepExecutionErrorBody
```

**Async**

```python
try:
    response = await async_client.getworkflowstepexecution.get_workflow_step_execution("some example string")
    # TODO: Handle 'response' of type GetWorkflowStepExecutionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetWorkflowStepExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>step_execution_id</code> | <code>str</code> | The unique identifier for the runtime instance of the workflow step that you want to get runtime details for. To get the identifiers for the steps that ran in a workflow, call ListWorkflowStepExecutions. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetWorkflowStepExecutionResponse](amazon_ec2_image_builder/models/get_workflow_step_execution_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[GetWorkflowStepExecutionErrorBody](amazon_ec2_image_builder/errors/get_workflow_step_execution_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Importcomponent

> Source: [Importcomponent](amazon_ec2_image_builder/apis/importcomponent.py)

<details>
<summary><code>def import_component(*, body: ImportComponentRequest | ImportComponentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ImportComponentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Imports a component and transforms its data into a component document. For the SHELL format, Image Builder wraps your script in a component document with a single step that runs the script.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.importcomponent.import_component(
        body=ImportComponentRequest(
            name="my-example-imported-component",
            semantic_version="1.0.0",
            description="Installs my application from an imported shell script",
            type_=TypeEc2ImageBuilderImportcomponentApi.BUILD,
            platform=PlatformEc2ImageBuilderImportcomponentApi.LINUX,
            data="sudo yum update -y\nsudo yum -y install my-app\n",
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE88888",
        ),
    )
    # TODO: Handle 'response' of type ImportComponentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ImportComponentErrorBody
```

**Async**

```python
try:
    response = await async_client.importcomponent.import_component(
        body=ImportComponentRequest(
            name="my-example-imported-component",
            semantic_version="1.0.0",
            description="Installs my application from an imported shell script",
            type_=TypeEc2ImageBuilderImportcomponentApi.BUILD,
            platform=PlatformEc2ImageBuilderImportcomponentApi.LINUX,
            data="sudo yum update -y\nsudo yum -y install my-app\n",
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE88888",
        ),
    )
    # TODO: Handle 'response' of type ImportComponentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ImportComponentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ImportComponentRequest](amazon_ec2_image_builder/models/import_component_request.py) \| [ImportComponentRequestDict](amazon_ec2_image_builder/models/import_component_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ImportComponentResponse](amazon_ec2_image_builder/models/import_component_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[ImportComponentErrorBody](amazon_ec2_image_builder/errors/import_component_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Importvmimage

> Source: [Importvmimage](amazon_ec2_image_builder/apis/importvmimage.py)

<details>
<summary><code>def import_vm_image(*, body: ImportVmImageRequest | ImportVmImageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ImportVmImageResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Image Builder image resource from an Amazon EC2 VM import task. The response returns as soon as Image Builder creates the image resource in the PENDING state. Image Builder then monitors the import task asynchronously. When the task completes, Image Builder records the AMI that it produced as the new image's output resource and marks the image AVAILABLE. You can then use the imported image as the base image for your recipes. To create the VM import task, use the Amazon EC2 API ImportImage operation, or the import-image CLI command.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.importvmimage.import_vm_image(
        body=ImportVmImageRequest(
            name="my-example-imported-image",
            semantic_version="1.0.0",
            platform=PlatformEc2ImageBuilderImportvmimageApi.LINUX,
            os_version="Amazon Linux 2",
            vm_import_task_id="import-ami-1234567890abcdef0",
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE00000",
        ),
    )
    # TODO: Handle 'response' of type ImportVmImageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ImportVmImageErrorBody
```

**Async**

```python
try:
    response = await async_client.importvmimage.import_vm_image(
        body=ImportVmImageRequest(
            name="my-example-imported-image",
            semantic_version="1.0.0",
            platform=PlatformEc2ImageBuilderImportvmimageApi.LINUX,
            os_version="Amazon Linux 2",
            vm_import_task_id="import-ami-1234567890abcdef0",
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE00000",
        ),
    )
    # TODO: Handle 'response' of type ImportVmImageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ImportVmImageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ImportVmImageRequest](amazon_ec2_image_builder/models/import_vm_image_request.py) \| [ImportVmImageRequestDict](amazon_ec2_image_builder/models/import_vm_image_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ImportVmImageResponse](amazon_ec2_image_builder/models/import_vm_image_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[ImportVmImageErrorBody](amazon_ec2_image_builder/errors/import_vm_image_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ListComponents

> Source: [ListComponents](amazon_ec2_image_builder/apis/list_components.py)

<details>
<summary><code>def list_components(*, body: ListComponentsRequest | ListComponentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListComponentsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the list of components that you have access to. By default, the response doesn't include components in the DEPRECATED state. To list deprecated components, use the status filter with the value DEPRECATED. The semantic version has four nodes: ../. You can assign values for the first three, and can filter on all of them. Filtering: You can use wildcards (x) to specify the most recent versions or nodes when selecting the base image or components for your recipe. When you use a wildcard in any node, all nodes to the right of the first wildcard must also be wildcards.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.list_components.list_components(
        body=ListComponentsRequest(owner=Owner.SELF, filters=[Filter(name="platform", values=["Linux"])])
    )
    # TODO: Handle 'response' of type ListComponentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListComponentsErrorBody
```

**Async**

```python
try:
    response = await async_client.list_components.list_components(
        body=ListComponentsRequest(owner=Owner.SELF, filters=[Filter(name="platform", values=["Linux"])])
    )
    # TODO: Handle 'response' of type ListComponentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListComponentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListComponentsRequest](amazon_ec2_image_builder/models/list_components_request.py) \| [ListComponentsRequestDict](amazon_ec2_image_builder/models/list_components_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListComponentsResponse](amazon_ec2_image_builder/models/list_components_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[ListComponentsErrorBody](amazon_ec2_image_builder/errors/list_components_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ListImages

> Source: [ListImages](amazon_ec2_image_builder/apis/list_images.py)

<details>
<summary><code>def list_images(*, body: ListImagesRequest | ListImagesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListImagesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the list of images that you have access to.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.list_images.list_images(
        body=ListImagesRequest(owner=OwnerEc2ImageBuilderListImagesApi.SELF, by_name=False)
    )
    # TODO: Handle 'response' of type ListImagesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListImagesErrorBody
```

**Async**

```python
try:
    response = await async_client.list_images.list_images(
        body=ListImagesRequest(owner=OwnerEc2ImageBuilderListImagesApi.SELF, by_name=False)
    )
    # TODO: Handle 'response' of type ListImagesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListImagesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListImagesRequest](amazon_ec2_image_builder/models/list_images_request.py) \| [ListImagesRequestDict](amazon_ec2_image_builder/models/list_images_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListImagesResponse](amazon_ec2_image_builder/models/list_images_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[ListImagesErrorBody](amazon_ec2_image_builder/errors/list_images_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Listcomponentbuildversions

> Source: [Listcomponentbuildversions](amazon_ec2_image_builder/apis/listcomponentbuildversions.py)

<details>
<summary><code>def list_component_build_versions(*, body: ListComponentBuildVersionsRequest | ListComponentBuildVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListComponentBuildVersionsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of component build versions for the specified component version ARN. You can only list build versions for components that your account owns. Deprecated build versions aren't included in the results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.listcomponentbuildversions.list_component_build_versions(
        body=ListComponentBuildVersionsRequest(
            component_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-component/1.0.0"
        ),
    )
    # TODO: Handle 'response' of type ListComponentBuildVersionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListComponentBuildVersionsErrorBody
```

**Async**

```python
try:
    response = await async_client.listcomponentbuildversions.list_component_build_versions(
        body=ListComponentBuildVersionsRequest(
            component_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-component/1.0.0"
        ),
    )
    # TODO: Handle 'response' of type ListComponentBuildVersionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListComponentBuildVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListComponentBuildVersionsRequest](amazon_ec2_image_builder/models/list_component_build_versions_request.py) \| [ListComponentBuildVersionsRequestDict](amazon_ec2_image_builder/models/list_component_build_versions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListComponentBuildVersionsResponse](amazon_ec2_image_builder/models/list_component_build_versions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[ListComponentBuildVersionsErrorBody](amazon_ec2_image_builder/errors/list_component_build_versions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Listcontainerrecipes

> Source: [Listcontainerrecipes](amazon_ec2_image_builder/apis/listcontainerrecipes.py)

<details>
<summary><code>def list_container_recipes(*, body: ListContainerRecipesRequest | ListContainerRecipesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListContainerRecipesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of container recipes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.listcontainerrecipes.list_container_recipes(
        body=ListContainerRecipesRequest(owner=OwnerEc2ImageBuilderListcontainerrecipesApi.SELF)
    )
    # TODO: Handle 'response' of type ListContainerRecipesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListContainerRecipesErrorBody
```

**Async**

```python
try:
    response = await async_client.listcontainerrecipes.list_container_recipes(
        body=ListContainerRecipesRequest(owner=OwnerEc2ImageBuilderListcontainerrecipesApi.SELF)
    )
    # TODO: Handle 'response' of type ListContainerRecipesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListContainerRecipesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListContainerRecipesRequest](amazon_ec2_image_builder/models/list_container_recipes_request.py) \| [ListContainerRecipesRequestDict](amazon_ec2_image_builder/models/list_container_recipes_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListContainerRecipesResponse](amazon_ec2_image_builder/models/list_container_recipes_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[ListContainerRecipesErrorBody](amazon_ec2_image_builder/errors/list_container_recipes_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Listdistributionconfigurations

> Source: [Listdistributionconfigurations](amazon_ec2_image_builder/apis/listdistributionconfigurations.py)

<details>
<summary><code>def list_distribution_configurations(*, body: ListDistributionConfigurationsRequest | ListDistributionConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListDistributionConfigurationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of distribution configurations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.listdistributionconfigurations.list_distribution_configurations(
        body=ListDistributionConfigurationsRequest(
            filters=[Filter(name="name", values=["my-example-distribution-configuration"])]
        ),
    )
    # TODO: Handle 'response' of type ListDistributionConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDistributionConfigurationsErrorBody
```

**Async**

```python
try:
    response = await async_client.listdistributionconfigurations.list_distribution_configurations(
        body=ListDistributionConfigurationsRequest(
            filters=[Filter(name="name", values=["my-example-distribution-configuration"])]
        ),
    )
    # TODO: Handle 'response' of type ListDistributionConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDistributionConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListDistributionConfigurationsRequest](amazon_ec2_image_builder/models/list_distribution_configurations_request.py) \| [ListDistributionConfigurationsRequestDict](amazon_ec2_image_builder/models/list_distribution_configurations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListDistributionConfigurationsResponse](amazon_ec2_image_builder/models/list_distribution_configurations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[ListDistributionConfigurationsErrorBody](amazon_ec2_image_builder/errors/list_distribution_configurations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Listimagebuildversions

> Source: [Listimagebuildversions](amazon_ec2_image_builder/apis/listimagebuildversions.py)

<details>
<summary><code>def list_image_build_versions(*, body: ListImageBuildVersionsRequest | ListImageBuildVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListImageBuildVersionsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of image build versions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.listimagebuildversions.list_image_build_versions(
        body=ListImageBuildVersionsRequest(
            image_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0"
        ),
    )
    # TODO: Handle 'response' of type ListImageBuildVersionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListImageBuildVersionsErrorBody
```

**Async**

```python
try:
    response = await async_client.listimagebuildversions.list_image_build_versions(
        body=ListImageBuildVersionsRequest(
            image_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0"
        ),
    )
    # TODO: Handle 'response' of type ListImageBuildVersionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListImageBuildVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListImageBuildVersionsRequest](amazon_ec2_image_builder/models/list_image_build_versions_request.py) \| [ListImageBuildVersionsRequestDict](amazon_ec2_image_builder/models/list_image_build_versions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListImageBuildVersionsResponse](amazon_ec2_image_builder/models/list_image_build_versions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[ListImageBuildVersionsErrorBody](amazon_ec2_image_builder/errors/list_image_build_versions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Listimagepackages

> Source: [Listimagepackages](amazon_ec2_image_builder/apis/listimagepackages.py)

<details>
<summary><code>def list_image_packages(*, body: ListImagePackagesRequest | ListImagePackagesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListImagePackagesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the packages that are associated with an image build version, as determined by Amazon Web Services Systems Manager Inventory at build time.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.listimagepackages.list_image_packages(
        body=ListImagePackagesRequest(
            image_build_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"
        ),
    )
    # TODO: Handle 'response' of type ListImagePackagesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListImagePackagesErrorBody
```

**Async**

```python
try:
    response = await async_client.listimagepackages.list_image_packages(
        body=ListImagePackagesRequest(
            image_build_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"
        ),
    )
    # TODO: Handle 'response' of type ListImagePackagesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListImagePackagesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListImagePackagesRequest](amazon_ec2_image_builder/models/list_image_packages_request.py) \| [ListImagePackagesRequestDict](amazon_ec2_image_builder/models/list_image_packages_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListImagePackagesResponse](amazon_ec2_image_builder/models/list_image_packages_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[ListImagePackagesErrorBody](amazon_ec2_image_builder/errors/list_image_packages_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_ec2_image_builder/models/resource_not_found_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Listimagepipelineimages

> Source: [Listimagepipelineimages](amazon_ec2_image_builder/apis/listimagepipelineimages.py)

<details>
<summary><code>def list_image_pipeline_images(*, body: ListImagePipelineImagesRequest | ListImagePipelineImagesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListImagePipelineImagesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of images created by the specified pipeline.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.listimagepipelineimages.list_image_pipeline_images(
        body=ListImagePipelineImagesRequest(
            image_pipeline_arn="arn:aws:imagebuilder:us-west-2:111122223333:image-pipeline/my-example-pipeline"
        ),
    )
    # TODO: Handle 'response' of type ListImagePipelineImagesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListImagePipelineImagesErrorBody
```

**Async**

```python
try:
    response = await async_client.listimagepipelineimages.list_image_pipeline_images(
        body=ListImagePipelineImagesRequest(
            image_pipeline_arn="arn:aws:imagebuilder:us-west-2:111122223333:image-pipeline/my-example-pipeline"
        ),
    )
    # TODO: Handle 'response' of type ListImagePipelineImagesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListImagePipelineImagesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListImagePipelineImagesRequest](amazon_ec2_image_builder/models/list_image_pipeline_images_request.py) \| [ListImagePipelineImagesRequestDict](amazon_ec2_image_builder/models/list_image_pipeline_images_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListImagePipelineImagesResponse](amazon_ec2_image_builder/models/list_image_pipeline_images_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[ListImagePipelineImagesErrorBody](amazon_ec2_image_builder/errors/list_image_pipeline_images_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_ec2_image_builder/models/resource_not_found_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Listimagepipelines

> Source: [Listimagepipelines](amazon_ec2_image_builder/apis/listimagepipelines.py)

<details>
<summary><code>def list_image_pipelines(*, body: ListImagePipelinesRequest | ListImagePipelinesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListImagePipelinesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of image pipelines.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.listimagepipelines.list_image_pipelines(
        body=ListImagePipelinesRequest(filters=[Filter(name="name", values=["my-example-pipeline"])])
    )
    # TODO: Handle 'response' of type ListImagePipelinesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListImagePipelinesErrorBody
```

**Async**

```python
try:
    response = await async_client.listimagepipelines.list_image_pipelines(
        body=ListImagePipelinesRequest(filters=[Filter(name="name", values=["my-example-pipeline"])])
    )
    # TODO: Handle 'response' of type ListImagePipelinesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListImagePipelinesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListImagePipelinesRequest](amazon_ec2_image_builder/models/list_image_pipelines_request.py) \| [ListImagePipelinesRequestDict](amazon_ec2_image_builder/models/list_image_pipelines_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListImagePipelinesResponse](amazon_ec2_image_builder/models/list_image_pipelines_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[ListImagePipelinesErrorBody](amazon_ec2_image_builder/errors/list_image_pipelines_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Listimagerecipes

> Source: [Listimagerecipes](amazon_ec2_image_builder/apis/listimagerecipes.py)

<details>
<summary><code>def list_image_recipes(*, body: ListImageRecipesRequest | ListImageRecipesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListImageRecipesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of image recipes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.listimagerecipes.list_image_recipes(
        body=ListImageRecipesRequest(owner=OwnerEc2ImageBuilderListimagerecipesApi.SELF)
    )
    # TODO: Handle 'response' of type ListImageRecipesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListImageRecipesErrorBody
```

**Async**

```python
try:
    response = await async_client.listimagerecipes.list_image_recipes(
        body=ListImageRecipesRequest(owner=OwnerEc2ImageBuilderListimagerecipesApi.SELF)
    )
    # TODO: Handle 'response' of type ListImageRecipesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListImageRecipesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListImageRecipesRequest](amazon_ec2_image_builder/models/list_image_recipes_request.py) \| [ListImageRecipesRequestDict](amazon_ec2_image_builder/models/list_image_recipes_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListImageRecipesResponse](amazon_ec2_image_builder/models/list_image_recipes_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[ListImageRecipesErrorBody](amazon_ec2_image_builder/errors/list_image_recipes_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Listimagescanfindingaggregations

> Source: [Listimagescanfindingaggregations](amazon_ec2_image_builder/apis/listimagescanfindingaggregations.py)

<details>
<summary><code>def list_image_scan_finding_aggregations(*, body: ListImageScanFindingAggregationsRequest | ListImageScanFindingAggregationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListImageScanFindingAggregationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of image scan aggregations for your account. You can filter by the type of key that Image Builder uses to group results. For example, if you want to get a list of findings by severity level for one of your pipelines, you might specify your pipeline with the imagePipelineArn filter. If you don't specify a filter, Image Builder returns an aggregation for your account. To streamline results, you can use the following filters in your request: imageBuildVersionArn imagePipelineArn vulnerabilityId

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.listimagescanfindingaggregations.list_image_scan_finding_aggregations(
        body=ListImageScanFindingAggregationsRequest(
            filter=Filter(
                name="imagePipelineArn",
                values=["arn:aws:imagebuilder:us-west-2:111122223333:image-pipeline/my-example-pipeline"],
            ),
        ),
    )
    # TODO: Handle 'response' of type ListImageScanFindingAggregationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListImageScanFindingAggregationsErrorBody
```

**Async**

```python
try:
    response = await async_client.listimagescanfindingaggregations.list_image_scan_finding_aggregations(
        body=ListImageScanFindingAggregationsRequest(
            filter=Filter(
                name="imagePipelineArn",
                values=["arn:aws:imagebuilder:us-west-2:111122223333:image-pipeline/my-example-pipeline"],
            ),
        ),
    )
    # TODO: Handle 'response' of type ListImageScanFindingAggregationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListImageScanFindingAggregationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListImageScanFindingAggregationsRequest](amazon_ec2_image_builder/models/list_image_scan_finding_aggregations_request.py) \| [ListImageScanFindingAggregationsRequestDict](amazon_ec2_image_builder/models/list_image_scan_finding_aggregations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListImageScanFindingAggregationsResponse](amazon_ec2_image_builder/models/list_image_scan_finding_aggregations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[ListImageScanFindingAggregationsErrorBody](amazon_ec2_image_builder/errors/list_image_scan_finding_aggregations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Listimagescanfindings

> Source: [Listimagescanfindings](amazon_ec2_image_builder/apis/listimagescanfindings.py)

<details>
<summary><code>def list_image_scan_findings(*, body: ListImageScanFindingsRequest | ListImageScanFindingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListImageScanFindingsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of image scan findings for your account. Amazon Inspector generates the findings when it scans images that have scanning enabled.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.listimagescanfindings.list_image_scan_findings(
        body=ListImageScanFindingsRequest(
            filters=[
                ImageScanFindingsFilter(
                    name="imageBuildVersionArn",
                    values=["arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"],
                ),
            ],
        ),
    )
    # TODO: Handle 'response' of type ListImageScanFindingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListImageScanFindingsErrorBody
```

**Async**

```python
try:
    response = await async_client.listimagescanfindings.list_image_scan_findings(
        body=ListImageScanFindingsRequest(
            filters=[
                ImageScanFindingsFilter(
                    name="imageBuildVersionArn",
                    values=["arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"],
                ),
            ],
        ),
    )
    # TODO: Handle 'response' of type ListImageScanFindingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListImageScanFindingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListImageScanFindingsRequest](amazon_ec2_image_builder/models/list_image_scan_findings_request.py) \| [ListImageScanFindingsRequestDict](amazon_ec2_image_builder/models/list_image_scan_findings_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListImageScanFindingsResponse](amazon_ec2_image_builder/models/list_image_scan_findings_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[ListImageScanFindingsErrorBody](amazon_ec2_image_builder/errors/list_image_scan_findings_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Listinfrastructureconfigurations

> Source: [Listinfrastructureconfigurations](amazon_ec2_image_builder/apis/listinfrastructureconfigurations.py)

<details>
<summary><code>def list_infrastructure_configurations(*, body: ListInfrastructureConfigurationsRequest | ListInfrastructureConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListInfrastructureConfigurationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of infrastructure configurations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.listinfrastructureconfigurations.list_infrastructure_configurations(
        body=ListInfrastructureConfigurationsRequest(
            filters=[Filter(name="name", values=["my-example-infrastructure-configuration"])]
        ),
    )
    # TODO: Handle 'response' of type ListInfrastructureConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListInfrastructureConfigurationsErrorBody
```

**Async**

```python
try:
    response = await async_client.listinfrastructureconfigurations.list_infrastructure_configurations(
        body=ListInfrastructureConfigurationsRequest(
            filters=[Filter(name="name", values=["my-example-infrastructure-configuration"])]
        ),
    )
    # TODO: Handle 'response' of type ListInfrastructureConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListInfrastructureConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListInfrastructureConfigurationsRequest](amazon_ec2_image_builder/models/list_infrastructure_configurations_request.py) \| [ListInfrastructureConfigurationsRequestDict](amazon_ec2_image_builder/models/list_infrastructure_configurations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListInfrastructureConfigurationsResponse](amazon_ec2_image_builder/models/list_infrastructure_configurations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[ListInfrastructureConfigurationsErrorBody](amazon_ec2_image_builder/errors/list_infrastructure_configurations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Listworkflowexecutions

> Source: [Listworkflowexecutions](amazon_ec2_image_builder/apis/listworkflowexecutions.py)

<details>
<summary><code>def list_workflow_executions(*, body: ListWorkflowExecutionsRequest | ListWorkflowExecutionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListWorkflowExecutionsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of workflow runtime instance metadata objects for a specific image build version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.listworkflowexecutions.list_workflow_executions(
        body=ListWorkflowExecutionsRequest(
            image_build_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"
        ),
    )
    # TODO: Handle 'response' of type ListWorkflowExecutionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWorkflowExecutionsErrorBody
```

**Async**

```python
try:
    response = await async_client.listworkflowexecutions.list_workflow_executions(
        body=ListWorkflowExecutionsRequest(
            image_build_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"
        ),
    )
    # TODO: Handle 'response' of type ListWorkflowExecutionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWorkflowExecutionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListWorkflowExecutionsRequest](amazon_ec2_image_builder/models/list_workflow_executions_request.py) \| [ListWorkflowExecutionsRequestDict](amazon_ec2_image_builder/models/list_workflow_executions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListWorkflowExecutionsResponse](amazon_ec2_image_builder/models/list_workflow_executions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[ListWorkflowExecutionsErrorBody](amazon_ec2_image_builder/errors/list_workflow_executions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Listworkflowstepexecutions

> Source: [Listworkflowstepexecutions](amazon_ec2_image_builder/apis/listworkflowstepexecutions.py)

<details>
<summary><code>def list_workflow_step_executions(*, body: ListWorkflowStepExecutionsRequest | ListWorkflowStepExecutionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListWorkflowStepExecutionsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns runtime data for each step in a runtime instance of the workflow that you specify in the request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.listworkflowstepexecutions.list_workflow_step_executions(
        body=ListWorkflowStepExecutionsRequest(workflow_execution_id="wf-165b1cb6-3a62-4618-a021-94ddcbe32908")
    )
    # TODO: Handle 'response' of type ListWorkflowStepExecutionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWorkflowStepExecutionsErrorBody
```

**Async**

```python
try:
    response = await async_client.listworkflowstepexecutions.list_workflow_step_executions(
        body=ListWorkflowStepExecutionsRequest(workflow_execution_id="wf-165b1cb6-3a62-4618-a021-94ddcbe32908")
    )
    # TODO: Handle 'response' of type ListWorkflowStepExecutionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWorkflowStepExecutionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListWorkflowStepExecutionsRequest](amazon_ec2_image_builder/models/list_workflow_step_executions_request.py) \| [ListWorkflowStepExecutionsRequestDict](amazon_ec2_image_builder/models/list_workflow_step_executions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListWorkflowStepExecutionsResponse](amazon_ec2_image_builder/models/list_workflow_step_executions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[ListWorkflowStepExecutionsErrorBody](amazon_ec2_image_builder/errors/list_workflow_step_executions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_ec2_image_builder/apis/operations.py)

<details>
<summary><code>def cancel_lifecycle_execution(*, body: CancelLifecycleExecutionRequest | CancelLifecycleExecutionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CancelLifecycleExecutionResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels a lifecycle execution – a single run of lifecycle actions that a lifecycle policy or a StartResourceStateUpdate request started. You can only cancel an execution that hasn't reached a terminal state. Cancellation is asynchronous and doesn't undo completed lifecycle actions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.cancel_lifecycle_execution(
        body=CancelLifecycleExecutionRequest(
            lifecycle_execution_id="lce-401aefc3-a829-46f6-8fc2-91497988a503",
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE97531",
        ),
    )
    # TODO: Handle 'response' of type CancelLifecycleExecutionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelLifecycleExecutionErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.cancel_lifecycle_execution(
        body=CancelLifecycleExecutionRequest(
            lifecycle_execution_id="lce-401aefc3-a829-46f6-8fc2-91497988a503",
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE97531",
        ),
    )
    # TODO: Handle 'response' of type CancelLifecycleExecutionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelLifecycleExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CancelLifecycleExecutionRequest](amazon_ec2_image_builder/models/cancel_lifecycle_execution_request.py) \| [CancelLifecycleExecutionRequestDict](amazon_ec2_image_builder/models/cancel_lifecycle_execution_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CancelLifecycleExecutionResponse](amazon_ec2_image_builder/models/cancel_lifecycle_execution_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[CancelLifecycleExecutionErrorBody](amazon_ec2_image_builder/errors/cancel_lifecycle_execution_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_lifecycle_policy(*, body: CreateLifecyclePolicyRequest | CreateLifecyclePolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateLifecyclePolicyResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a lifecycle policy resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.create_lifecycle_policy(
        body=CreateLifecyclePolicyRequest(
            name="my-example-lifecycle-policy",
            execution_role="arn:aws:iam::111122223333:role/my-example-lifecycle-role",
            resource_type=ResourceTypeCreateLifecyclePolicyRequest.AMI_IMAGE,
            policy_details=[
                LifecyclePolicyDetail(
                    action=LifecyclePolicyDetailAction(type_=TypeEc2ImageBuilderOperationsApi.DELETE),
                    filter=LifecyclePolicyDetailFilter(
                        type_=TypeLifecyclePolicyDetailFilter.AGE, value=6, unit=Unit.MONTHS
                    ),
                ),
            ],
            resource_selection=LifecyclePolicyResourceSelection(tag_map={"Environment": "test"}),
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE13579",
        ),
    )
    # TODO: Handle 'response' of type CreateLifecyclePolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLifecyclePolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.create_lifecycle_policy(
        body=CreateLifecyclePolicyRequest(
            name="my-example-lifecycle-policy",
            execution_role="arn:aws:iam::111122223333:role/my-example-lifecycle-role",
            resource_type=ResourceTypeCreateLifecyclePolicyRequest.AMI_IMAGE,
            policy_details=[
                LifecyclePolicyDetail(
                    action=LifecyclePolicyDetailAction(type_=TypeEc2ImageBuilderOperationsApi.DELETE),
                    filter=LifecyclePolicyDetailFilter(
                        type_=TypeLifecyclePolicyDetailFilter.AGE, value=6, unit=Unit.MONTHS
                    ),
                ),
            ],
            resource_selection=LifecyclePolicyResourceSelection(tag_map={"Environment": "test"}),
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE13579",
        ),
    )
    # TODO: Handle 'response' of type CreateLifecyclePolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLifecyclePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateLifecyclePolicyRequest](amazon_ec2_image_builder/models/create_lifecycle_policy_request.py) \| [CreateLifecyclePolicyRequestDict](amazon_ec2_image_builder/models/create_lifecycle_policy_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateLifecyclePolicyResponse](amazon_ec2_image_builder/models/create_lifecycle_policy_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[CreateLifecyclePolicyErrorBody](amazon_ec2_image_builder/errors/create_lifecycle_policy_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_ec2_image_builder/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 412 | <code>[DryRunOperationException](amazon_ec2_image_builder/models/dry_run_operation_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_workflow(*, body: CreateWorkflowRequest | CreateWorkflowRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateWorkflowResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new workflow or a new version of an existing workflow. If a workflow with the same name and semantic version already exists, and your request changes its configuration, Image Builder creates a new build version. If the configuration is identical to the latest build version, the request fails because that workflow configuration already exists.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.create_workflow(
        body=CreateWorkflowRequest(
            name="my-example-workflow",
            semantic_version="1.0.0",
            description="Workflow to build an AMI",
            data="name: my-example-workflow\ndescription: Workflow to build an AMI\nschemaVersion: 1.0\nsteps:\n  - name: LaunchBuildInstance\n    action: LaunchInstance\n    onFailure: Abort\n    inputs:\n      waitFor: ssmAgent\n  - name: ApplyBuildComponents\n    action: ExecuteComponents\n    onFailure: Abort\n    inputs:\n      instanceId.$: $.stepOutputs.LaunchBuildInstance.instanceId\n  - name: CreateOutputAMI\n    action: CreateImage\n    onFailure: Abort\n    inputs:\n      instanceId.$: $.stepOutputs.LaunchBuildInstance.instanceId\n  - name: TerminateBuildInstance\n    action: TerminateInstance\n    onFailure: Continue\n    inputs:\n      instanceId.$: $.stepOutputs.LaunchBuildInstance.instanceId\n",
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE54321",
            type_=TypeCreateWorkflowRequest.BUILD,
        ),
    )
    # TODO: Handle 'response' of type CreateWorkflowResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateWorkflowErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.create_workflow(
        body=CreateWorkflowRequest(
            name="my-example-workflow",
            semantic_version="1.0.0",
            description="Workflow to build an AMI",
            data="name: my-example-workflow\ndescription: Workflow to build an AMI\nschemaVersion: 1.0\nsteps:\n  - name: LaunchBuildInstance\n    action: LaunchInstance\n    onFailure: Abort\n    inputs:\n      waitFor: ssmAgent\n  - name: ApplyBuildComponents\n    action: ExecuteComponents\n    onFailure: Abort\n    inputs:\n      instanceId.$: $.stepOutputs.LaunchBuildInstance.instanceId\n  - name: CreateOutputAMI\n    action: CreateImage\n    onFailure: Abort\n    inputs:\n      instanceId.$: $.stepOutputs.LaunchBuildInstance.instanceId\n  - name: TerminateBuildInstance\n    action: TerminateInstance\n    onFailure: Continue\n    inputs:\n      instanceId.$: $.stepOutputs.LaunchBuildInstance.instanceId\n",
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE54321",
            type_=TypeCreateWorkflowRequest.BUILD,
        ),
    )
    # TODO: Handle 'response' of type CreateWorkflowResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateWorkflowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateWorkflowRequest](amazon_ec2_image_builder/models/create_workflow_request.py) \| [CreateWorkflowRequestDict](amazon_ec2_image_builder/models/create_workflow_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateWorkflowResponse](amazon_ec2_image_builder/models/create_workflow_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[CreateWorkflowErrorBody](amazon_ec2_image_builder/errors/create_workflow_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_ec2_image_builder/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 412 | <code>[DryRunOperationException](amazon_ec2_image_builder/models/dry_run_operation_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_lifecycle_policy(lifecycle_policy_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteLifecyclePolicyResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified lifecycle policy resource. Deleting the policy removes its schedule, so no further lifecycle runs occur for that policy. If a lifecycle execution is in progress for the policy, Image Builder cancels it. Deletion doesn't revert actions that the policy already applied to your resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.delete_lifecycle_policy("some example string")
    # TODO: Handle 'response' of type DeleteLifecyclePolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLifecyclePolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.delete_lifecycle_policy("some example string")
    # TODO: Handle 'response' of type DeleteLifecyclePolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLifecyclePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>lifecycle_policy_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the lifecycle policy resource to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteLifecyclePolicyResponse](amazon_ec2_image_builder/models/delete_lifecycle_policy_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[DeleteLifecyclePolicyErrorBody](amazon_ec2_image_builder/errors/delete_lifecycle_policy_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_workflow(workflow_build_version_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteWorkflowResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specific workflow resource. You can't delete a workflow build version while an image pipeline references it. The request fails with ResourceDependencyException.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.delete_workflow("some example string")
    # TODO: Handle 'response' of type DeleteWorkflowResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteWorkflowErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.delete_workflow("some example string")
    # TODO: Handle 'response' of type DeleteWorkflowResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteWorkflowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_build_version_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the workflow resource to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteWorkflowResponse](amazon_ec2_image_builder/models/delete_workflow_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[DeleteWorkflowErrorBody](amazon_ec2_image_builder/errors/delete_workflow_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def distribute_image(*, body: DistributeImageRequest | DistributeImageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DistributeImageResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Distributes an existing AMI to target Regions and accounts without running the full image build process. This operation only runs the distribution phase on an image that has already been built.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.distribute_image(
        body=DistributeImageRequest(
            source_image="ami-1234567890abcdef0",
            distribution_configuration_arn="arn:aws:imagebuilder:us-west-2:111122223333:distribution-configuration/my-example-distribution-configuration",
            execution_role="arn:aws:iam::111122223333:role/aws-service-role/imagebuilder.amazonaws.com/AWSServiceRoleForImageBuilder",
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE86420",
        ),
    )
    # TODO: Handle 'response' of type DistributeImageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DistributeImageErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.distribute_image(
        body=DistributeImageRequest(
            source_image="ami-1234567890abcdef0",
            distribution_configuration_arn="arn:aws:imagebuilder:us-west-2:111122223333:distribution-configuration/my-example-distribution-configuration",
            execution_role="arn:aws:iam::111122223333:role/aws-service-role/imagebuilder.amazonaws.com/AWSServiceRoleForImageBuilder",
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE86420",
        ),
    )
    # TODO: Handle 'response' of type DistributeImageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DistributeImageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DistributeImageRequest](amazon_ec2_image_builder/models/distribute_image_request.py) \| [DistributeImageRequestDict](amazon_ec2_image_builder/models/distribute_image_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DistributeImageResponse](amazon_ec2_image_builder/models/distribute_image_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[DistributeImageErrorBody](amazon_ec2_image_builder/errors/distribute_image_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_ec2_image_builder/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_ec2_image_builder/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_ec2_image_builder/models/resource_not_found_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_lifecycle_execution(lifecycle_execution_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetLifecycleExecutionResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves runtime information for a lifecycle execution – a single run of lifecycle actions that a lifecycle policy or a StartResourceStateUpdate request started.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_lifecycle_execution("some example string")
    # TODO: Handle 'response' of type GetLifecycleExecutionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLifecycleExecutionErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_lifecycle_execution("some example string")
    # TODO: Handle 'response' of type GetLifecycleExecutionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLifecycleExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>lifecycle_execution_id</code> | <code>str</code> | The unique identifier for a runtime instance of the lifecycle policy. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetLifecycleExecutionResponse](amazon_ec2_image_builder/models/get_lifecycle_execution_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[GetLifecycleExecutionErrorBody](amazon_ec2_image_builder/errors/get_lifecycle_execution_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_lifecycle_policy(lifecycle_policy_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> GetLifecyclePolicyResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves details for the specified image lifecycle policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_lifecycle_policy("some example string")
    # TODO: Handle 'response' of type GetLifecyclePolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLifecyclePolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_lifecycle_policy("some example string")
    # TODO: Handle 'response' of type GetLifecyclePolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLifecyclePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>lifecycle_policy_arn</code> | <code>str</code> | Specifies the Amazon Resource Name (ARN) of the image lifecycle policy resource to get. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetLifecyclePolicyResponse](amazon_ec2_image_builder/models/get_lifecycle_policy_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[GetLifecyclePolicyErrorBody](amazon_ec2_image_builder/errors/get_lifecycle_policy_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_marketplace_resource(*, body: GetMarketplaceResourceRequest | GetMarketplaceResourceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetMarketplaceResourceResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Verifies the subscription and performs resource dependency checks on the requested Amazon Web Services Marketplace resource. The caller must be entitled to the resource. For Amazon Web Services Marketplace components, the response contains fields to download the components and their artifacts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_marketplace_resource()
    # TODO: Handle 'response' of type GetMarketplaceResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMarketplaceResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_marketplace_resource()
    # TODO: Handle 'response' of type GetMarketplaceResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMarketplaceResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetMarketplaceResourceRequest](amazon_ec2_image_builder/models/get_marketplace_resource_request.py) \| [GetMarketplaceResourceRequestDict](amazon_ec2_image_builder/models/get_marketplace_resource_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetMarketplaceResourceResponse](amazon_ec2_image_builder/models/get_marketplace_resource_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[GetMarketplaceResourceErrorBody](amazon_ec2_image_builder/errors/get_marketplace_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_workflow(workflow_build_version_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> GetWorkflowResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a workflow resource object.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_workflow("some example string")
    # TODO: Handle 'response' of type GetWorkflowResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetWorkflowErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_workflow("some example string")
    # TODO: Handle 'response' of type GetWorkflowResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetWorkflowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_build_version_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the workflow resource that you want to get. You can specify a build version ARN, or a version ARN with or without wildcards (x) in its version segments. Image Builder resolves version and wildcard ARNs to the most recent matching build version. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetWorkflowResponse](amazon_ec2_image_builder/models/get_workflow_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[GetWorkflowErrorBody](amazon_ec2_image_builder/errors/get_workflow_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def import_disk_image(*, body: ImportDiskImageRequest | ImportDiskImageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ImportDiskImageResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Imports a Windows operating system image from a verified Microsoft ISO disk file. The following disk images are supported: Windows 11 Enterprise The response returns as soon as Image Builder creates the new image resource in the PENDING state. The conversion from ISO file to AMI then runs asynchronously on an EC2 instance that Image Builder launches with the specified infrastructure configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.import_disk_image(
        body=ImportDiskImageRequest(
            name="my-example-imported-image",
            semantic_version="1.0.0",
            platform="Windows",
            os_version="Microsoft Windows 11",
            infrastructure_configuration_arn="arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure",
            uri="s3://amzn-s3-demo-bucket/Win11_23H2_English_x64.iso",
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE12345",
        ),
    )
    # TODO: Handle 'response' of type ImportDiskImageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ImportDiskImageErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.import_disk_image(
        body=ImportDiskImageRequest(
            name="my-example-imported-image",
            semantic_version="1.0.0",
            platform="Windows",
            os_version="Microsoft Windows 11",
            infrastructure_configuration_arn="arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure",
            uri="s3://amzn-s3-demo-bucket/Win11_23H2_English_x64.iso",
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE12345",
        ),
    )
    # TODO: Handle 'response' of type ImportDiskImageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ImportDiskImageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ImportDiskImageRequest](amazon_ec2_image_builder/models/import_disk_image_request.py) \| [ImportDiskImageRequestDict](amazon_ec2_image_builder/models/import_disk_image_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ImportDiskImageResponse](amazon_ec2_image_builder/models/import_disk_image_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[ImportDiskImageErrorBody](amazon_ec2_image_builder/errors/import_disk_image_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_ec2_image_builder/models/access_denied_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_ec2_image_builder/models/too_many_requests_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_lifecycle_execution_resources(*, body: ListLifecycleExecutionResourcesRequest | ListLifecycleExecutionResourcesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListLifecycleExecutionResourcesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists resources that the runtime instance of the image lifecycle identified for lifecycle actions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_lifecycle_execution_resources(
        body=ListLifecycleExecutionResourcesRequest(lifecycle_execution_id="lce-401aefc3-a829-46f6-8fc2-91497988a503")
    )
    # TODO: Handle 'response' of type ListLifecycleExecutionResourcesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLifecycleExecutionResourcesErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_lifecycle_execution_resources(
        body=ListLifecycleExecutionResourcesRequest(lifecycle_execution_id="lce-401aefc3-a829-46f6-8fc2-91497988a503")
    )
    # TODO: Handle 'response' of type ListLifecycleExecutionResourcesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLifecycleExecutionResourcesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListLifecycleExecutionResourcesRequest](amazon_ec2_image_builder/models/list_lifecycle_execution_resources_request.py) \| [ListLifecycleExecutionResourcesRequestDict](amazon_ec2_image_builder/models/list_lifecycle_execution_resources_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListLifecycleExecutionResourcesResponse](amazon_ec2_image_builder/models/list_lifecycle_execution_resources_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[ListLifecycleExecutionResourcesErrorBody](amazon_ec2_image_builder/errors/list_lifecycle_execution_resources_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_lifecycle_executions(*, body: ListLifecycleExecutionsRequest | ListLifecycleExecutionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListLifecycleExecutionsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the lifecycle runtime history for the specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_lifecycle_executions(
        body=ListLifecycleExecutionsRequest(
            resource_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"
        ),
    )
    # TODO: Handle 'response' of type ListLifecycleExecutionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLifecycleExecutionsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_lifecycle_executions(
        body=ListLifecycleExecutionsRequest(
            resource_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"
        ),
    )
    # TODO: Handle 'response' of type ListLifecycleExecutionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLifecycleExecutionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListLifecycleExecutionsRequest](amazon_ec2_image_builder/models/list_lifecycle_executions_request.py) \| [ListLifecycleExecutionsRequestDict](amazon_ec2_image_builder/models/list_lifecycle_executions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListLifecycleExecutionsResponse](amazon_ec2_image_builder/models/list_lifecycle_executions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[ListLifecycleExecutionsErrorBody](amazon_ec2_image_builder/errors/list_lifecycle_executions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_lifecycle_policies(*, body: ListLifecyclePoliciesRequest | ListLifecyclePoliciesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListLifecyclePoliciesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of lifecycle policies in your Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_lifecycle_policies(
        body=ListLifecyclePoliciesRequest(filters=[Filter(name="status", values=["ENABLED"])])
    )
    # TODO: Handle 'response' of type ListLifecyclePoliciesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLifecyclePoliciesErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_lifecycle_policies(
        body=ListLifecyclePoliciesRequest(filters=[Filter(name="status", values=["ENABLED"])])
    )
    # TODO: Handle 'response' of type ListLifecyclePoliciesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLifecyclePoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListLifecyclePoliciesRequest](amazon_ec2_image_builder/models/list_lifecycle_policies_request.py) \| [ListLifecyclePoliciesRequestDict](amazon_ec2_image_builder/models/list_lifecycle_policies_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListLifecyclePoliciesResponse](amazon_ec2_image_builder/models/list_lifecycle_policies_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[ListLifecyclePoliciesErrorBody](amazon_ec2_image_builder/errors/list_lifecycle_policies_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_waiting_workflow_steps(*, body: ListWaitingWorkflowStepsRequest | ListWaitingWorkflowStepsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListWaitingWorkflowStepsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the workflow steps in your Amazon Web Services account that have paused at a WaitForAction step, and are waiting for you to respond. To send a response, call SendWorkflowStepAction.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_waiting_workflow_steps(body=ListWaitingWorkflowStepsRequest(max_results=25))
    # TODO: Handle 'response' of type ListWaitingWorkflowStepsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWaitingWorkflowStepsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_waiting_workflow_steps(
        body=ListWaitingWorkflowStepsRequest(max_results=25)
    )
    # TODO: Handle 'response' of type ListWaitingWorkflowStepsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWaitingWorkflowStepsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListWaitingWorkflowStepsRequest](amazon_ec2_image_builder/models/list_waiting_workflow_steps_request.py) \| [ListWaitingWorkflowStepsRequestDict](amazon_ec2_image_builder/models/list_waiting_workflow_steps_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListWaitingWorkflowStepsResponse](amazon_ec2_image_builder/models/list_waiting_workflow_steps_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[ListWaitingWorkflowStepsErrorBody](amazon_ec2_image_builder/errors/list_waiting_workflow_steps_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_workflow_build_versions(*, body: ListWorkflowBuildVersionsRequest | ListWorkflowBuildVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListWorkflowBuildVersionsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of build versions for a specific workflow resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_workflow_build_versions(
        body=ListWorkflowBuildVersionsRequest(
            workflow_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:workflow/build/my-example-workflow/1.0.0"
        ),
    )
    # TODO: Handle 'response' of type ListWorkflowBuildVersionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWorkflowBuildVersionsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_workflow_build_versions(
        body=ListWorkflowBuildVersionsRequest(
            workflow_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:workflow/build/my-example-workflow/1.0.0"
        ),
    )
    # TODO: Handle 'response' of type ListWorkflowBuildVersionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWorkflowBuildVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListWorkflowBuildVersionsRequest](amazon_ec2_image_builder/models/list_workflow_build_versions_request.py) \| [ListWorkflowBuildVersionsRequestDict](amazon_ec2_image_builder/models/list_workflow_build_versions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListWorkflowBuildVersionsResponse](amazon_ec2_image_builder/models/list_workflow_build_versions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[ListWorkflowBuildVersionsErrorBody](amazon_ec2_image_builder/errors/list_workflow_build_versions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_workflows(*, body: ListWorkflowsRequest | ListWorkflowsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListWorkflowsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists workflow versions based on filtering parameters. To list the build versions of a specific workflow version, call ListWorkflowBuildVersions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_workflows(body=ListWorkflowsRequest(owner=OwnerEc2ImageBuilderOperationsApi.SELF))
    # TODO: Handle 'response' of type ListWorkflowsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWorkflowsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_workflows(
        body=ListWorkflowsRequest(owner=OwnerEc2ImageBuilderOperationsApi.SELF)
    )
    # TODO: Handle 'response' of type ListWorkflowsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWorkflowsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListWorkflowsRequest](amazon_ec2_image_builder/models/list_workflows_request.py) \| [ListWorkflowsRequestDict](amazon_ec2_image_builder/models/list_workflows_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListWorkflowsResponse](amazon_ec2_image_builder/models/list_workflows_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[ListWorkflowsErrorBody](amazon_ec2_image_builder/errors/list_workflows_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retry_image(*, body: RetryImageRequest | RetryImageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> RetryImageResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retries a failed or canceled image build without rebuilding the phases that already completed. The image re-runs asynchronously in place: the same build version returns to the test or distribution phase where it failed and continues from there. No new image build version is created. Retry is only supported for AMI-based images.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.retry_image(
        body=RetryImageRequest(
            image_build_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1",
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLEfffff",
        ),
    )
    # TODO: Handle 'response' of type RetryImageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetryImageErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.retry_image(
        body=RetryImageRequest(
            image_build_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1",
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLEfffff",
        ),
    )
    # TODO: Handle 'response' of type RetryImageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetryImageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RetryImageRequest](amazon_ec2_image_builder/models/retry_image_request.py) \| [RetryImageRequestDict](amazon_ec2_image_builder/models/retry_image_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[RetryImageResponse](amazon_ec2_image_builder/models/retry_image_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[RetryImageErrorBody](amazon_ec2_image_builder/errors/retry_image_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def send_workflow_step_action(*, body: SendWorkflowStepActionRequest | SendWorkflowStepActionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> SendWorkflowStepActionResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sends an action to a workflow step that has paused at a WaitForAction step, so that image creation can continue. To find the steps that are waiting for an action, call ListWaitingWorkflowSteps.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.send_workflow_step_action(
        body=SendWorkflowStepActionRequest(
            step_execution_id="step-8eb24d7a-036e-46b5-94a3-90a5d8b5ac4a",
            image_build_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-wait-recipe/1.0.0/1",
            action=Action.STOP,
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE67890",
        ),
    )
    # TODO: Handle 'response' of type SendWorkflowStepActionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SendWorkflowStepActionErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.send_workflow_step_action(
        body=SendWorkflowStepActionRequest(
            step_execution_id="step-8eb24d7a-036e-46b5-94a3-90a5d8b5ac4a",
            image_build_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-wait-recipe/1.0.0/1",
            action=Action.STOP,
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE67890",
        ),
    )
    # TODO: Handle 'response' of type SendWorkflowStepActionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SendWorkflowStepActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SendWorkflowStepActionRequest](amazon_ec2_image_builder/models/send_workflow_step_action_request.py) \| [SendWorkflowStepActionRequestDict](amazon_ec2_image_builder/models/send_workflow_step_action_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SendWorkflowStepActionResponse](amazon_ec2_image_builder/models/send_workflow_step_action_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[SendWorkflowStepActionErrorBody](amazon_ec2_image_builder/errors/send_workflow_step_action_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_ec2_image_builder/models/resource_not_found_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_resource_state_update(*, body: StartResourceStateUpdateRequest | StartResourceStateUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartResourceStateUpdateResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Begins an ad-hoc state change for the specified image build version. This is a one-time operation - if you schedule the update, it runs only once. If the request includes underlying resources, or schedules the update far enough in the future, Image Builder runs the update as an asynchronous lifecycle execution and returns its identifier. Otherwise, for target states other than DELETED, the state change applies immediately. If a request that starts a lifecycle execution arrives while the image already has one in progress, Image Builder rejects it.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.start_resource_state_update(
        body=StartResourceStateUpdateRequest(
            resource_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1",
            state=ResourceState(status=StatusResourceState.DEPRECATED),
            execution_role="arn:aws:iam::111122223333:role/my-example-state-update-role",
            include_resources=ResourceStateUpdateIncludeResources(amis=True),
            update_at=datetime(2026, 9, 11, 21, 20, 0, tzinfo=timezone.utc),
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE24680",
        ),
    )
    # TODO: Handle 'response' of type StartResourceStateUpdateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartResourceStateUpdateErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.start_resource_state_update(
        body=StartResourceStateUpdateRequest(
            resource_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1",
            state=ResourceState(status=StatusResourceState.DEPRECATED),
            execution_role="arn:aws:iam::111122223333:role/my-example-state-update-role",
            include_resources=ResourceStateUpdateIncludeResources(amis=True),
            update_at=datetime(2026, 9, 11, 21, 20, 0, tzinfo=timezone.utc),
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE24680",
        ),
    )
    # TODO: Handle 'response' of type StartResourceStateUpdateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartResourceStateUpdateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[StartResourceStateUpdateRequest](amazon_ec2_image_builder/models/start_resource_state_update_request.py) \| [StartResourceStateUpdateRequestDict](amazon_ec2_image_builder/models/start_resource_state_update_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StartResourceStateUpdateResponse](amazon_ec2_image_builder/models/start_resource_state_update_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[StartResourceStateUpdateErrorBody](amazon_ec2_image_builder/errors/start_resource_state_update_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_ec2_image_builder/models/resource_not_found_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_lifecycle_policy(*, body: UpdateLifecyclePolicyRequest | UpdateLifecyclePolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateLifecyclePolicyResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified lifecycle policy. The request replaces the existing policy configuration rather than merging changes, so re-specify every setting that you want to keep. The resourceType must match the existing policy's value.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.update_lifecycle_policy(
        body=UpdateLifecyclePolicyRequest(
            lifecycle_policy_arn="arn:aws:imagebuilder:us-west-2:111122223333:lifecycle-policy/my-example-policy",
            description="Deletes AMI images and their snapshots after 12 months, retaining the 3 most recent",
            status=StatusUpdateLifecyclePolicyRequest.ENABLED,
            execution_role="arn:aws:iam::111122223333:role/my-example-lifecycle-role",
            resource_type=ResourceTypeUpdateLifecyclePolicyRequest.AMI_IMAGE,
            policy_details=[
                LifecyclePolicyDetail(
                    action=LifecyclePolicyDetailAction(
                        type_=TypeEc2ImageBuilderOperationsApi.DELETE,
                        include_resources=LifecyclePolicyDetailActionIncludeResources(amis=True, snapshots=True),
                    ),
                    filter=LifecyclePolicyDetailFilter(
                        type_=TypeLifecyclePolicyDetailFilter.AGE, value=12, unit=Unit.MONTHS, retain_at_least=3
                    ),
                ),
            ],
            resource_selection=LifecyclePolicyResourceSelection(tag_map={"environment": "production"}),
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLEaaaaa",
        ),
    )
    # TODO: Handle 'response' of type UpdateLifecyclePolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLifecyclePolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.update_lifecycle_policy(
        body=UpdateLifecyclePolicyRequest(
            lifecycle_policy_arn="arn:aws:imagebuilder:us-west-2:111122223333:lifecycle-policy/my-example-policy",
            description="Deletes AMI images and their snapshots after 12 months, retaining the 3 most recent",
            status=StatusUpdateLifecyclePolicyRequest.ENABLED,
            execution_role="arn:aws:iam::111122223333:role/my-example-lifecycle-role",
            resource_type=ResourceTypeUpdateLifecyclePolicyRequest.AMI_IMAGE,
            policy_details=[
                LifecyclePolicyDetail(
                    action=LifecyclePolicyDetailAction(
                        type_=TypeEc2ImageBuilderOperationsApi.DELETE,
                        include_resources=LifecyclePolicyDetailActionIncludeResources(amis=True, snapshots=True),
                    ),
                    filter=LifecyclePolicyDetailFilter(
                        type_=TypeLifecyclePolicyDetailFilter.AGE, value=12, unit=Unit.MONTHS, retain_at_least=3
                    ),
                ),
            ],
            resource_selection=LifecyclePolicyResourceSelection(tag_map={"environment": "production"}),
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLEaaaaa",
        ),
    )
    # TODO: Handle 'response' of type UpdateLifecyclePolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLifecyclePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateLifecyclePolicyRequest](amazon_ec2_image_builder/models/update_lifecycle_policy_request.py) \| [UpdateLifecyclePolicyRequestDict](amazon_ec2_image_builder/models/update_lifecycle_policy_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateLifecyclePolicyResponse](amazon_ec2_image_builder/models/update_lifecycle_policy_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[UpdateLifecyclePolicyErrorBody](amazon_ec2_image_builder/errors/update_lifecycle_policy_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Putcomponentpolicy

> Source: [Putcomponentpolicy](amazon_ec2_image_builder/apis/putcomponentpolicy.py)

<details>
<summary><code>def put_component_policy(*, body: PutComponentPolicyRequest | PutComponentPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PutComponentPolicyResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Applies a policy to a component. The preferred way to share resources is with the RAM API CreateResourceShare. If you use the PutComponentPolicy operation instead, you must also call the RAM API PromoteResourceShareCreatedFromPolicy. Otherwise, the resource isn't visible to the principals that it's shared with.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.putcomponentpolicy.put_component_policy(
        body=PutComponentPolicyRequest(
            component_arn="arn:aws:imagebuilder:us-west-2:111122223333:component/my-shared-component/1.0.0/1",
            policy="{\"Version\": \"2012-10-17\", \"Statement\": [{\"Effect\": \"Allow\", \"Principal\": {\"AWS\": \"arn:aws:iam::444455556666:root\"}, \"Action\": [\"imagebuilder:GetComponent\", \"imagebuilder:ListComponents\"], \"Resource\": [\"arn:aws:imagebuilder:us-west-2:111122223333:component/my-shared-component/1.0.0/1\"]}]}",
        ),
    )
    # TODO: Handle 'response' of type PutComponentPolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutComponentPolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.putcomponentpolicy.put_component_policy(
        body=PutComponentPolicyRequest(
            component_arn="arn:aws:imagebuilder:us-west-2:111122223333:component/my-shared-component/1.0.0/1",
            policy="{\"Version\": \"2012-10-17\", \"Statement\": [{\"Effect\": \"Allow\", \"Principal\": {\"AWS\": \"arn:aws:iam::444455556666:root\"}, \"Action\": [\"imagebuilder:GetComponent\", \"imagebuilder:ListComponents\"], \"Resource\": [\"arn:aws:imagebuilder:us-west-2:111122223333:component/my-shared-component/1.0.0/1\"]}]}",
        ),
    )
    # TODO: Handle 'response' of type PutComponentPolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutComponentPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PutComponentPolicyRequest](amazon_ec2_image_builder/models/put_component_policy_request.py) \| [PutComponentPolicyRequestDict](amazon_ec2_image_builder/models/put_component_policy_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PutComponentPolicyResponse](amazon_ec2_image_builder/models/put_component_policy_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[PutComponentPolicyErrorBody](amazon_ec2_image_builder/errors/put_component_policy_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_ec2_image_builder/models/resource_not_found_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Putcontainerrecipepolicy

> Source: [Putcontainerrecipepolicy](amazon_ec2_image_builder/apis/putcontainerrecipepolicy.py)

<details>
<summary><code>def put_container_recipe_policy(*, body: PutContainerRecipePolicyRequest | PutContainerRecipePolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PutContainerRecipePolicyResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Applies a policy to a container recipe. The preferred way to share resources is with the RAM API CreateResourceShare. If you use the PutContainerRecipePolicy operation instead, you must also call the RAM API PromoteResourceShareCreatedFromPolicy. Otherwise, the resource isn't visible to the principals that it's shared with.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.putcontainerrecipepolicy.put_container_recipe_policy(
        body=PutContainerRecipePolicyRequest(
            container_recipe_arn="arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe-shared/1.0.0",
            policy="{\"Version\": \"2012-10-17\", \"Statement\": [{\"Sid\": \"AllowSharedAccountContainerRecipeAccess\", \"Effect\": \"Allow\", \"Principal\": {\"AWS\": \"arn:aws:iam::444455556666:root\"}, \"Action\": [\"imagebuilder:GetContainerRecipe\", \"imagebuilder:ListContainerRecipes\"], \"Resource\": \"arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe-shared/1.0.0\"}]}",
        ),
    )
    # TODO: Handle 'response' of type PutContainerRecipePolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutContainerRecipePolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.putcontainerrecipepolicy.put_container_recipe_policy(
        body=PutContainerRecipePolicyRequest(
            container_recipe_arn="arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe-shared/1.0.0",
            policy="{\"Version\": \"2012-10-17\", \"Statement\": [{\"Sid\": \"AllowSharedAccountContainerRecipeAccess\", \"Effect\": \"Allow\", \"Principal\": {\"AWS\": \"arn:aws:iam::444455556666:root\"}, \"Action\": [\"imagebuilder:GetContainerRecipe\", \"imagebuilder:ListContainerRecipes\"], \"Resource\": \"arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe-shared/1.0.0\"}]}",
        ),
    )
    # TODO: Handle 'response' of type PutContainerRecipePolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutContainerRecipePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PutContainerRecipePolicyRequest](amazon_ec2_image_builder/models/put_container_recipe_policy_request.py) \| [PutContainerRecipePolicyRequestDict](amazon_ec2_image_builder/models/put_container_recipe_policy_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PutContainerRecipePolicyResponse](amazon_ec2_image_builder/models/put_container_recipe_policy_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[PutContainerRecipePolicyErrorBody](amazon_ec2_image_builder/errors/put_container_recipe_policy_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_ec2_image_builder/models/resource_not_found_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Putimagepolicy

> Source: [Putimagepolicy](amazon_ec2_image_builder/apis/putimagepolicy.py)

<details>
<summary><code>def put_image_policy(*, body: PutImagePolicyRequest | PutImagePolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PutImagePolicyResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Applies a policy to an image. The preferred way to share resources is with the RAM API CreateResourceShare. If you use the PutImagePolicy operation instead, you must also call the RAM API PromoteResourceShareCreatedFromPolicy. Otherwise, the resource isn't visible to the principals that it's shared with.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.putimagepolicy.put_image_policy(
        body=PutImagePolicyRequest(
            image_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1",
            policy="{\"Version\": \"2012-10-17\", \"Statement\": [{\"Effect\": \"Allow\", \"Principal\": {\"AWS\": \"arn:aws:iam::444455556666:root\"}, \"Action\": [\"imagebuilder:GetImage\", \"imagebuilder:ListImages\"], \"Resource\": [\"arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1\"]}]}",
        ),
    )
    # TODO: Handle 'response' of type PutImagePolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutImagePolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.putimagepolicy.put_image_policy(
        body=PutImagePolicyRequest(
            image_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1",
            policy="{\"Version\": \"2012-10-17\", \"Statement\": [{\"Effect\": \"Allow\", \"Principal\": {\"AWS\": \"arn:aws:iam::444455556666:root\"}, \"Action\": [\"imagebuilder:GetImage\", \"imagebuilder:ListImages\"], \"Resource\": [\"arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1\"]}]}",
        ),
    )
    # TODO: Handle 'response' of type PutImagePolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutImagePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PutImagePolicyRequest](amazon_ec2_image_builder/models/put_image_policy_request.py) \| [PutImagePolicyRequestDict](amazon_ec2_image_builder/models/put_image_policy_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PutImagePolicyResponse](amazon_ec2_image_builder/models/put_image_policy_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[PutImagePolicyErrorBody](amazon_ec2_image_builder/errors/put_image_policy_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_ec2_image_builder/models/resource_not_found_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Putimagerecipepolicy

> Source: [Putimagerecipepolicy](amazon_ec2_image_builder/apis/putimagerecipepolicy.py)

<details>
<summary><code>def put_image_recipe_policy(*, body: PutImageRecipePolicyRequest | PutImageRecipePolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PutImageRecipePolicyResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Applies a policy to an image recipe. The preferred way to share resources is with the RAM API CreateResourceShare. If you use the PutImageRecipePolicy operation instead, you must also call the RAM API PromoteResourceShareCreatedFromPolicy. Otherwise, the resource isn't visible to the principals that it's shared with.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.putimagerecipepolicy.put_image_recipe_policy(
        body=PutImageRecipePolicyRequest(
            image_recipe_arn="arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0",
            policy="{\"Version\": \"2012-10-17\", \"Statement\": [{\"Effect\": \"Allow\", \"Principal\": {\"AWS\": \"arn:aws:iam::444455556666:root\"}, \"Action\": [\"imagebuilder:GetImageRecipe\", \"imagebuilder:ListImageRecipes\"], \"Resource\": \"arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0\"}]}",
        ),
    )
    # TODO: Handle 'response' of type PutImageRecipePolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutImageRecipePolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.putimagerecipepolicy.put_image_recipe_policy(
        body=PutImageRecipePolicyRequest(
            image_recipe_arn="arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0",
            policy="{\"Version\": \"2012-10-17\", \"Statement\": [{\"Effect\": \"Allow\", \"Principal\": {\"AWS\": \"arn:aws:iam::444455556666:root\"}, \"Action\": [\"imagebuilder:GetImageRecipe\", \"imagebuilder:ListImageRecipes\"], \"Resource\": \"arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0\"}]}",
        ),
    )
    # TODO: Handle 'response' of type PutImageRecipePolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutImageRecipePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PutImageRecipePolicyRequest](amazon_ec2_image_builder/models/put_image_recipe_policy_request.py) \| [PutImageRecipePolicyRequestDict](amazon_ec2_image_builder/models/put_image_recipe_policy_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PutImageRecipePolicyResponse](amazon_ec2_image_builder/models/put_image_recipe_policy_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[PutImageRecipePolicyErrorBody](amazon_ec2_image_builder/errors/put_image_recipe_policy_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_ec2_image_builder/models/resource_not_found_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Startimagepipelineexecution

> Source: [Startimagepipelineexecution](amazon_ec2_image_builder/apis/startimagepipelineexecution.py)

<details>
<summary><code>def start_image_pipeline_execution(*, body: StartImagePipelineExecutionRequest | StartImagePipelineExecutionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartImagePipelineExecutionResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Manually triggers a pipeline to create an image. You can start a build this way whether the pipeline is enabled or disabled. The response returns as soon as Image Builder creates the new image resource and queues the build. Use the returned imageBuildVersionArn with GetImage to track build progress.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.startimagepipelineexecution.start_image_pipeline_execution(
        body=StartImagePipelineExecutionRequest(
            image_pipeline_arn="arn:aws:imagebuilder:us-west-2:111122223333:image-pipeline/my-example-pipeline",
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE66666",
        ),
    )
    # TODO: Handle 'response' of type StartImagePipelineExecutionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartImagePipelineExecutionErrorBody
```

**Async**

```python
try:
    response = await async_client.startimagepipelineexecution.start_image_pipeline_execution(
        body=StartImagePipelineExecutionRequest(
            image_pipeline_arn="arn:aws:imagebuilder:us-west-2:111122223333:image-pipeline/my-example-pipeline",
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE66666",
        ),
    )
    # TODO: Handle 'response' of type StartImagePipelineExecutionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartImagePipelineExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[StartImagePipelineExecutionRequest](amazon_ec2_image_builder/models/start_image_pipeline_execution_request.py) \| [StartImagePipelineExecutionRequestDict](amazon_ec2_image_builder/models/start_image_pipeline_execution_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StartImagePipelineExecutionResponse](amazon_ec2_image_builder/models/start_image_pipeline_execution_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[StartImagePipelineExecutionErrorBody](amazon_ec2_image_builder/errors/start_image_pipeline_execution_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_ec2_image_builder/models/resource_not_found_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_ec2_image_builder/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ListTagsForResourceResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the list of tags for the specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource whose tags you want to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListTagsForResourceResponse](amazon_ec2_image_builder/models/list_tags_for_resource_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_ec2_image_builder/errors/list_tags_for_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidParameterException](amazon_ec2_image_builder/models/invalid_parameter_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_ec2_image_builder/models/resource_not_found_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a tag to a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.tag_resource(
        "some example string", body=TagsRequest(tags={"Environment": "Production", "CostCenter": "12345"})
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.tag_resource(
        "some example string", body=TagsRequest(tags={"Environment": "Production", "CostCenter": "12345"})
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource that you want to tag. |
| <code>body</code> | <code>[TagsRequest](amazon_ec2_image_builder/models/tags_request.py) \| [TagsRequestDict](amazon_ec2_image_builder/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_ec2_image_builder/errors/tag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidParameterException](amazon_ec2_image_builder/models/invalid_parameter_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_ec2_image_builder/models/resource_not_found_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a tag from a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource that you want to untag. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The tag keys to remove from the resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_ec2_image_builder/errors/untag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidParameterException](amazon_ec2_image_builder/models/invalid_parameter_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_ec2_image_builder/models/resource_not_found_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Updatedistributionconfiguration

> Source: [Updatedistributionconfiguration](amazon_ec2_image_builder/apis/updatedistributionconfiguration.py)

<details>
<summary><code>def update_distribution_configuration(*, body: UpdateDistributionConfigurationRequest | UpdateDistributionConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateDistributionConfigurationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a distribution configuration. Distribution configurations define and configure the outputs for your images, including the target Regions, accounts, and settings for each Region. This operation doesn't support selective updates. The request replaces the stored configuration, so include every setting that you want to keep.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.updatedistributionconfiguration.update_distribution_configuration(
        body=UpdateDistributionConfigurationRequest(
            distribution_configuration_arn="arn:aws:imagebuilder:us-west-2:111122223333:distribution-configuration/my-example-distribution",
            distributions=[
                Distribution(
                    region="us-west-2",
                    ami_distribution_configuration=AmiDistributionConfiguration(
                        name="my-example-image-{{ imagebuilder:buildDate }}"
                    ),
                ),
            ],
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLEccccc",
        ),
    )
    # TODO: Handle 'response' of type UpdateDistributionConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDistributionConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.updatedistributionconfiguration.update_distribution_configuration(
        body=UpdateDistributionConfigurationRequest(
            distribution_configuration_arn="arn:aws:imagebuilder:us-west-2:111122223333:distribution-configuration/my-example-distribution",
            distributions=[
                Distribution(
                    region="us-west-2",
                    ami_distribution_configuration=AmiDistributionConfiguration(
                        name="my-example-image-{{ imagebuilder:buildDate }}"
                    ),
                ),
            ],
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLEccccc",
        ),
    )
    # TODO: Handle 'response' of type UpdateDistributionConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDistributionConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateDistributionConfigurationRequest](amazon_ec2_image_builder/models/update_distribution_configuration_request.py) \| [UpdateDistributionConfigurationRequestDict](amazon_ec2_image_builder/models/update_distribution_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateDistributionConfigurationResponse](amazon_ec2_image_builder/models/update_distribution_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[UpdateDistributionConfigurationErrorBody](amazon_ec2_image_builder/errors/update_distribution_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Updateimagepipeline

> Source: [Updateimagepipeline](amazon_ec2_image_builder/apis/updateimagepipeline.py)

<details>
<summary><code>def update_image_pipeline(*, body: UpdateImagePipelineRequest | UpdateImagePipelineRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateImagePipelineResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an image pipeline. Use image pipelines to automate the creation and distribution of images. You must specify exactly one recipe for your image, using either a containerRecipeArn or an imageRecipeArn. The recipe must be the same type, image or container, as the pipeline's current recipe. UpdateImagePipeline does not support selective updates. The request replaces the pipeline's entire configuration, so include every setting that you want to keep. Any optional property that you omit is removed or reset to its default.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.updateimagepipeline.update_image_pipeline(
        body=UpdateImagePipelineRequest(
            image_pipeline_arn="arn:aws:imagebuilder:us-west-2:111122223333:image-pipeline/my-example-pipeline",
            image_recipe_arn="arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0",
            infrastructure_configuration_arn="arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure",
            schedule=Schedule(
                schedule_expression="cron(0 6 * * ? *)",
                pipeline_execution_start_condition=PipelineExecutionStartCondition.EXPRESSION_MATCH_AND_DEPENDENCY_UPDATES_AVAILABLE,
            ),
            status=StatusEc2ImageBuilderUpdateimagepipelineApi.ENABLED,
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLEddddd",
        ),
    )
    # TODO: Handle 'response' of type UpdateImagePipelineResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateImagePipelineErrorBody
```

**Async**

```python
try:
    response = await async_client.updateimagepipeline.update_image_pipeline(
        body=UpdateImagePipelineRequest(
            image_pipeline_arn="arn:aws:imagebuilder:us-west-2:111122223333:image-pipeline/my-example-pipeline",
            image_recipe_arn="arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0",
            infrastructure_configuration_arn="arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure",
            schedule=Schedule(
                schedule_expression="cron(0 6 * * ? *)",
                pipeline_execution_start_condition=PipelineExecutionStartCondition.EXPRESSION_MATCH_AND_DEPENDENCY_UPDATES_AVAILABLE,
            ),
            status=StatusEc2ImageBuilderUpdateimagepipelineApi.ENABLED,
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLEddddd",
        ),
    )
    # TODO: Handle 'response' of type UpdateImagePipelineResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateImagePipelineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateImagePipelineRequest](amazon_ec2_image_builder/models/update_image_pipeline_request.py) \| [UpdateImagePipelineRequestDict](amazon_ec2_image_builder/models/update_image_pipeline_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateImagePipelineResponse](amazon_ec2_image_builder/models/update_image_pipeline_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[UpdateImagePipelineErrorBody](amazon_ec2_image_builder/errors/update_image_pipeline_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Updateinfrastructureconfiguration

> Source: [Updateinfrastructureconfiguration](amazon_ec2_image_builder/apis/updateinfrastructureconfiguration.py)

<details>
<summary><code>def update_infrastructure_configuration(*, body: UpdateInfrastructureConfigurationRequest | UpdateInfrastructureConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateInfrastructureConfigurationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an infrastructure configuration. An infrastructure configuration defines the environment in which Image Builder builds and tests your image. This operation doesn't support selective updates. The request replaces the configuration, so include every setting that you want to keep. Omitted optional properties are cleared.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.updateinfrastructureconfiguration.update_infrastructure_configuration(
        body=UpdateInfrastructureConfigurationRequest(
            infrastructure_configuration_arn="arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure",
            description="An infrastructure configuration for Amazon Linux builds",
            instance_types=["t3.large", "t3.xlarge"],
            instance_profile_name="EC2InstanceProfileForImageBuilder",
            terminate_instance_on_failure=False,
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLEbbbbb",
        ),
    )
    # TODO: Handle 'response' of type UpdateInfrastructureConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateInfrastructureConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.updateinfrastructureconfiguration.update_infrastructure_configuration(
        body=UpdateInfrastructureConfigurationRequest(
            infrastructure_configuration_arn="arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure",
            description="An infrastructure configuration for Amazon Linux builds",
            instance_types=["t3.large", "t3.xlarge"],
            instance_profile_name="EC2InstanceProfileForImageBuilder",
            terminate_instance_on_failure=False,
            client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLEbbbbb",
        ),
    )
    # TODO: Handle 'response' of type UpdateInfrastructureConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateInfrastructureConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateInfrastructureConfigurationRequest](amazon_ec2_image_builder/models/update_infrastructure_configuration_request.py) \| [UpdateInfrastructureConfigurationRequestDict](amazon_ec2_image_builder/models/update_infrastructure_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ec2_image_builder/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateInfrastructureConfigurationResponse](amazon_ec2_image_builder/models/update_infrastructure_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_ec2_image_builder/core/exceptions.py)&#91;[UpdateInfrastructureConfigurationErrorBody](amazon_ec2_image_builder/errors/update_infrastructure_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ClientException](amazon_ec2_image_builder/models/client_exception.py)</code> |
| 403 | <code>[ForbiddenException](amazon_ec2_image_builder/models/forbidden_exception.py)</code> |
| 429 | <code>[CallRateLimitExceededException](amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py)</code> |
| 500 | <code>[ServiceException](amazon_ec2_image_builder/models/service_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](amazon_ec2_image_builder/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_ec2_image_builder/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>


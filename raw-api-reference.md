# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonEc2ImageBuilderClient](amazon_ec2_image_builder/client.py)

## Cancelimagecreation

> Source: [Cancelimagecreation](amazon_ec2_image_builder/apis/cancelimagecreation.py)

<details>
<summary><code>def cancel_image_creation(*, body: CancelImageCreationRequest | CancelImageCreationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CancelImageCreationResponse, CancelImageCreationErrorBody]</code></summary>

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
result = client.cancelimagecreation.with_raw_response.cancel_image_creation(
    body=CancelImageCreationRequest(
        image_build_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1",
        client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE77777",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelImageCreationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelImageCreationErrorBody
```

**Async**

```python
result = await async_client.cancelimagecreation.with_raw_response.cancel_image_creation(
    body=CancelImageCreationRequest(
        image_build_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1",
        client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE77777",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelImageCreationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelImageCreationErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[CancelImageCreationResponse](amazon_ec2_image_builder/models/cancel_image_creation_response.py), [CancelImageCreationErrorBody](amazon_ec2_image_builder/errors/cancel_image_creation_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CancelImageCreationResponse](amazon_ec2_image_builder/models/cancel_image_creation_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CancelImageCreationErrorBody](amazon_ec2_image_builder/errors/cancel_image_creation_error.py)</code>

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
<summary><code>def create_image(*, body: CreateImageRequest | CreateImageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateImageResponse, CreateImageErrorBody]</code></summary>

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
result = client.create_image.with_raw_response.create_image(
    body=CreateImageRequest(
        image_recipe_arn="arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0",
        infrastructure_configuration_arn="arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure",
        client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLEeeeee",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateImageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateImageErrorBody
```

**Async**

```python
result = await async_client.create_image.with_raw_response.create_image(
    body=CreateImageRequest(
        image_recipe_arn="arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0",
        infrastructure_configuration_arn="arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure",
        client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLEeeeee",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateImageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateImageErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[CreateImageResponse](amazon_ec2_image_builder/models/create_image_response.py), [CreateImageErrorBody](amazon_ec2_image_builder/errors/create_image_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateImageResponse](amazon_ec2_image_builder/models/create_image_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateImageErrorBody](amazon_ec2_image_builder/errors/create_image_error.py)</code>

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
<summary><code>def create_component(*, body: CreateComponentRequest | CreateComponentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateComponentResponse, CreateComponentErrorBody]</code></summary>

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
result = client.createcomponent.with_raw_response.create_component(
    body=CreateComponentRequest(
        name="my-example-parameterized-component",
        semantic_version="1.0.0",
        description="Installs a configurable version of my application",
        platform=Platform.LINUX,
        uri="s3://amzn-s3-demo-bucket/components/install-my-app.yaml",
        client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE10101",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateComponentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateComponentErrorBody
```

**Async**

```python
result = await async_client.createcomponent.with_raw_response.create_component(
    body=CreateComponentRequest(
        name="my-example-parameterized-component",
        semantic_version="1.0.0",
        description="Installs a configurable version of my application",
        platform=Platform.LINUX,
        uri="s3://amzn-s3-demo-bucket/components/install-my-app.yaml",
        client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE10101",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateComponentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateComponentErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[CreateComponentResponse](amazon_ec2_image_builder/models/create_component_response.py), [CreateComponentErrorBody](amazon_ec2_image_builder/errors/create_component_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateComponentResponse](amazon_ec2_image_builder/models/create_component_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateComponentErrorBody](amazon_ec2_image_builder/errors/create_component_error.py)</code>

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
<summary><code>def create_container_recipe(*, body: CreateContainerRecipeRequest | CreateContainerRecipeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateContainerRecipeResponse, CreateContainerRecipeErrorBody]</code></summary>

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
result = client.createcontainerrecipe.with_raw_response.create_container_recipe(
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
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateContainerRecipeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateContainerRecipeErrorBody
```

**Async**

```python
result = await async_client.createcontainerrecipe.with_raw_response.create_container_recipe(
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
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateContainerRecipeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateContainerRecipeErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[CreateContainerRecipeResponse](amazon_ec2_image_builder/models/create_container_recipe_response.py), [CreateContainerRecipeErrorBody](amazon_ec2_image_builder/errors/create_container_recipe_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateContainerRecipeResponse](amazon_ec2_image_builder/models/create_container_recipe_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateContainerRecipeErrorBody](amazon_ec2_image_builder/errors/create_container_recipe_error.py)</code>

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
<summary><code>def create_distribution_configuration(*, body: CreateDistributionConfigurationRequest | CreateDistributionConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDistributionConfigurationResponse, CreateDistributionConfigurationErrorBody]</code></summary>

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
result = client.createdistributionconfiguration.with_raw_response.create_distribution_configuration(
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
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDistributionConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDistributionConfigurationErrorBody
```

**Async**

```python
result = await async_client.createdistributionconfiguration.with_raw_response.create_distribution_configuration(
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
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDistributionConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDistributionConfigurationErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[CreateDistributionConfigurationResponse](amazon_ec2_image_builder/models/create_distribution_configuration_response.py), [CreateDistributionConfigurationErrorBody](amazon_ec2_image_builder/errors/create_distribution_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDistributionConfigurationResponse](amazon_ec2_image_builder/models/create_distribution_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDistributionConfigurationErrorBody](amazon_ec2_image_builder/errors/create_distribution_configuration_error.py)</code>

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
<summary><code>def create_image_pipeline(*, body: CreateImagePipelineRequest | CreateImagePipelineRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateImagePipelineResponse, CreateImagePipelineErrorBody]</code></summary>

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
result = client.createimagepipeline.with_raw_response.create_image_pipeline(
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
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateImagePipelineResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateImagePipelineErrorBody
```

**Async**

```python
result = await async_client.createimagepipeline.with_raw_response.create_image_pipeline(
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
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateImagePipelineResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateImagePipelineErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[CreateImagePipelineResponse](amazon_ec2_image_builder/models/create_image_pipeline_response.py), [CreateImagePipelineErrorBody](amazon_ec2_image_builder/errors/create_image_pipeline_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateImagePipelineResponse](amazon_ec2_image_builder/models/create_image_pipeline_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateImagePipelineErrorBody](amazon_ec2_image_builder/errors/create_image_pipeline_error.py)</code>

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
<summary><code>def create_image_recipe(*, body: CreateImageRecipeRequest | CreateImageRecipeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateImageRecipeResponse, CreateImageRecipeErrorBody]</code></summary>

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
result = client.createimagerecipe.with_raw_response.create_image_recipe(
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
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateImageRecipeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateImageRecipeErrorBody
```

**Async**

```python
result = await async_client.createimagerecipe.with_raw_response.create_image_recipe(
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
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateImageRecipeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateImageRecipeErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[CreateImageRecipeResponse](amazon_ec2_image_builder/models/create_image_recipe_response.py), [CreateImageRecipeErrorBody](amazon_ec2_image_builder/errors/create_image_recipe_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateImageRecipeResponse](amazon_ec2_image_builder/models/create_image_recipe_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateImageRecipeErrorBody](amazon_ec2_image_builder/errors/create_image_recipe_error.py)</code>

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
<summary><code>def create_infrastructure_configuration(*, body: CreateInfrastructureConfigurationRequest | CreateInfrastructureConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateInfrastructureConfigurationResponse, CreateInfrastructureConfigurationErrorBody]</code></summary>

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
result = client.createinfrastructureconfiguration.with_raw_response.create_infrastructure_configuration(
    body=CreateInfrastructureConfigurationRequest(
        name="my-example-infrastructure",
        description="An infrastructure configuration for Amazon Linux builds",
        instance_types=["t3.medium", "t3.large"],
        instance_profile_name="EC2InstanceProfileForImageBuilder",
        terminate_instance_on_failure=True,
        client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateInfrastructureConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateInfrastructureConfigurationErrorBody
```

**Async**

```python
result = await async_client.createinfrastructureconfiguration.with_raw_response.create_infrastructure_configuration(
    body=CreateInfrastructureConfigurationRequest(
        name="my-example-infrastructure",
        description="An infrastructure configuration for Amazon Linux builds",
        instance_types=["t3.medium", "t3.large"],
        instance_profile_name="EC2InstanceProfileForImageBuilder",
        terminate_instance_on_failure=True,
        client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateInfrastructureConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateInfrastructureConfigurationErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[CreateInfrastructureConfigurationResponse](amazon_ec2_image_builder/models/create_infrastructure_configuration_response.py), [CreateInfrastructureConfigurationErrorBody](amazon_ec2_image_builder/errors/create_infrastructure_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateInfrastructureConfigurationResponse](amazon_ec2_image_builder/models/create_infrastructure_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateInfrastructureConfigurationErrorBody](amazon_ec2_image_builder/errors/create_infrastructure_configuration_error.py)</code>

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
<summary><code>def delete_component(component_build_version_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteComponentResponse, DeleteComponentErrorBody]</code></summary>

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
result = client.deletecomponent.with_raw_response.delete_component("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteComponentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteComponentErrorBody
```

**Async**

```python
result = await async_client.deletecomponent.with_raw_response.delete_component("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteComponentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteComponentErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[DeleteComponentResponse](amazon_ec2_image_builder/models/delete_component_response.py), [DeleteComponentErrorBody](amazon_ec2_image_builder/errors/delete_component_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteComponentResponse](amazon_ec2_image_builder/models/delete_component_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteComponentErrorBody](amazon_ec2_image_builder/errors/delete_component_error.py)</code>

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
<summary><code>def delete_container_recipe(container_recipe_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteContainerRecipeResponse, DeleteContainerRecipeErrorBody]</code></summary>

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
result = client.deletecontainerrecipe.with_raw_response.delete_container_recipe("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteContainerRecipeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteContainerRecipeErrorBody
```

**Async**

```python
result = await async_client.deletecontainerrecipe.with_raw_response.delete_container_recipe("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteContainerRecipeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteContainerRecipeErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[DeleteContainerRecipeResponse](amazon_ec2_image_builder/models/delete_container_recipe_response.py), [DeleteContainerRecipeErrorBody](amazon_ec2_image_builder/errors/delete_container_recipe_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteContainerRecipeResponse](amazon_ec2_image_builder/models/delete_container_recipe_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteContainerRecipeErrorBody](amazon_ec2_image_builder/errors/delete_container_recipe_error.py)</code>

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
<summary><code>def delete_distribution_configuration(distribution_configuration_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteDistributionConfigurationResponse, DeleteDistributionConfigurationErrorBody]</code></summary>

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
result = client.deletedistributionconfiguration.with_raw_response.delete_distribution_configuration(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDistributionConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDistributionConfigurationErrorBody
```

**Async**

```python
result = await async_client.deletedistributionconfiguration.with_raw_response.delete_distribution_configuration(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDistributionConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDistributionConfigurationErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[DeleteDistributionConfigurationResponse](amazon_ec2_image_builder/models/delete_distribution_configuration_response.py), [DeleteDistributionConfigurationErrorBody](amazon_ec2_image_builder/errors/delete_distribution_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteDistributionConfigurationResponse](amazon_ec2_image_builder/models/delete_distribution_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDistributionConfigurationErrorBody](amazon_ec2_image_builder/errors/delete_distribution_configuration_error.py)</code>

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
<summary><code>def delete_image(image_build_version_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteImageResponse, DeleteImageErrorBody]</code></summary>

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
result = client.deleteimage.with_raw_response.delete_image("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteImageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteImageErrorBody
```

**Async**

```python
result = await async_client.deleteimage.with_raw_response.delete_image("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteImageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteImageErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[DeleteImageResponse](amazon_ec2_image_builder/models/delete_image_response.py), [DeleteImageErrorBody](amazon_ec2_image_builder/errors/delete_image_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteImageResponse](amazon_ec2_image_builder/models/delete_image_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteImageErrorBody](amazon_ec2_image_builder/errors/delete_image_error.py)</code>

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
<summary><code>def delete_image_pipeline(image_pipeline_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteImagePipelineResponse, DeleteImagePipelineErrorBody]</code></summary>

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
result = client.deleteimagepipeline.with_raw_response.delete_image_pipeline("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteImagePipelineResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteImagePipelineErrorBody
```

**Async**

```python
result = await async_client.deleteimagepipeline.with_raw_response.delete_image_pipeline("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteImagePipelineResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteImagePipelineErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[DeleteImagePipelineResponse](amazon_ec2_image_builder/models/delete_image_pipeline_response.py), [DeleteImagePipelineErrorBody](amazon_ec2_image_builder/errors/delete_image_pipeline_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteImagePipelineResponse](amazon_ec2_image_builder/models/delete_image_pipeline_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteImagePipelineErrorBody](amazon_ec2_image_builder/errors/delete_image_pipeline_error.py)</code>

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
<summary><code>def delete_image_recipe(image_recipe_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteImageRecipeResponse, DeleteImageRecipeErrorBody]</code></summary>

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
result = client.deleteimagerecipe.with_raw_response.delete_image_recipe("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteImageRecipeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteImageRecipeErrorBody
```

**Async**

```python
result = await async_client.deleteimagerecipe.with_raw_response.delete_image_recipe("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteImageRecipeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteImageRecipeErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[DeleteImageRecipeResponse](amazon_ec2_image_builder/models/delete_image_recipe_response.py), [DeleteImageRecipeErrorBody](amazon_ec2_image_builder/errors/delete_image_recipe_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteImageRecipeResponse](amazon_ec2_image_builder/models/delete_image_recipe_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteImageRecipeErrorBody](amazon_ec2_image_builder/errors/delete_image_recipe_error.py)</code>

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
<summary><code>def delete_infrastructure_configuration(infrastructure_configuration_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteInfrastructureConfigurationResponse, DeleteInfrastructureConfigurationErrorBody]</code></summary>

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
result = client.deleteinfrastructureconfiguration.with_raw_response.delete_infrastructure_configuration(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteInfrastructureConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteInfrastructureConfigurationErrorBody
```

**Async**

```python
result = await async_client.deleteinfrastructureconfiguration.with_raw_response.delete_infrastructure_configuration(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteInfrastructureConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteInfrastructureConfigurationErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[DeleteInfrastructureConfigurationResponse](amazon_ec2_image_builder/models/delete_infrastructure_configuration_response.py), [DeleteInfrastructureConfigurationErrorBody](amazon_ec2_image_builder/errors/delete_infrastructure_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteInfrastructureConfigurationResponse](amazon_ec2_image_builder/models/delete_infrastructure_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteInfrastructureConfigurationErrorBody](amazon_ec2_image_builder/errors/delete_infrastructure_configuration_error.py)</code>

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
<summary><code>def get_component(component_build_version_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetComponentResponse, GetComponentErrorBody]</code></summary>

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
result = client.get_component.with_raw_response.get_component("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetComponentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetComponentErrorBody
```

**Async**

```python
result = await async_client.get_component.with_raw_response.get_component("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetComponentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetComponentErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[GetComponentResponse](amazon_ec2_image_builder/models/get_component_response.py), [GetComponentErrorBody](amazon_ec2_image_builder/errors/get_component_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetComponentResponse](amazon_ec2_image_builder/models/get_component_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetComponentErrorBody](amazon_ec2_image_builder/errors/get_component_error.py)</code>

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
<summary><code>def get_component_policy(component_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetComponentPolicyResponse, GetComponentPolicyErrorBody]</code></summary>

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
result = client.getcomponentpolicy.with_raw_response.get_component_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetComponentPolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetComponentPolicyErrorBody
```

**Async**

```python
result = await async_client.getcomponentpolicy.with_raw_response.get_component_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetComponentPolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetComponentPolicyErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[GetComponentPolicyResponse](amazon_ec2_image_builder/models/get_component_policy_response.py), [GetComponentPolicyErrorBody](amazon_ec2_image_builder/errors/get_component_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetComponentPolicyResponse](amazon_ec2_image_builder/models/get_component_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetComponentPolicyErrorBody](amazon_ec2_image_builder/errors/get_component_policy_error.py)</code>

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
<summary><code>def get_container_recipe(container_recipe_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetContainerRecipeResponse, GetContainerRecipeErrorBody]</code></summary>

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
result = client.getcontainerrecipe.with_raw_response.get_container_recipe("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetContainerRecipeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContainerRecipeErrorBody
```

**Async**

```python
result = await async_client.getcontainerrecipe.with_raw_response.get_container_recipe("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetContainerRecipeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContainerRecipeErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[GetContainerRecipeResponse](amazon_ec2_image_builder/models/get_container_recipe_response.py), [GetContainerRecipeErrorBody](amazon_ec2_image_builder/errors/get_container_recipe_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetContainerRecipeResponse](amazon_ec2_image_builder/models/get_container_recipe_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetContainerRecipeErrorBody](amazon_ec2_image_builder/errors/get_container_recipe_error.py)</code>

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
<summary><code>def get_container_recipe_policy(container_recipe_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetContainerRecipePolicyResponse, GetContainerRecipePolicyErrorBody]</code></summary>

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
result = client.getcontainerrecipepolicy.with_raw_response.get_container_recipe_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetContainerRecipePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContainerRecipePolicyErrorBody
```

**Async**

```python
result = await async_client.getcontainerrecipepolicy.with_raw_response.get_container_recipe_policy(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetContainerRecipePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContainerRecipePolicyErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[GetContainerRecipePolicyResponse](amazon_ec2_image_builder/models/get_container_recipe_policy_response.py), [GetContainerRecipePolicyErrorBody](amazon_ec2_image_builder/errors/get_container_recipe_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetContainerRecipePolicyResponse](amazon_ec2_image_builder/models/get_container_recipe_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetContainerRecipePolicyErrorBody](amazon_ec2_image_builder/errors/get_container_recipe_policy_error.py)</code>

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
<summary><code>def get_distribution_configuration(distribution_configuration_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDistributionConfigurationResponse, GetDistributionConfigurationErrorBody]</code></summary>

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
result = client.getdistributionconfiguration.with_raw_response.get_distribution_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDistributionConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDistributionConfigurationErrorBody
```

**Async**

```python
result = await async_client.getdistributionconfiguration.with_raw_response.get_distribution_configuration(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDistributionConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDistributionConfigurationErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[GetDistributionConfigurationResponse](amazon_ec2_image_builder/models/get_distribution_configuration_response.py), [GetDistributionConfigurationErrorBody](amazon_ec2_image_builder/errors/get_distribution_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDistributionConfigurationResponse](amazon_ec2_image_builder/models/get_distribution_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDistributionConfigurationErrorBody](amazon_ec2_image_builder/errors/get_distribution_configuration_error.py)</code>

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
<summary><code>def get_image(image_build_version_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetImageResponse, GetImageErrorBody]</code></summary>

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
result = client.getimage.with_raw_response.get_image("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetImageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetImageErrorBody
```

**Async**

```python
result = await async_client.getimage.with_raw_response.get_image("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetImageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetImageErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[GetImageResponse](amazon_ec2_image_builder/models/get_image_response.py), [GetImageErrorBody](amazon_ec2_image_builder/errors/get_image_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetImageResponse](amazon_ec2_image_builder/models/get_image_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetImageErrorBody](amazon_ec2_image_builder/errors/get_image_error.py)</code>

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
<summary><code>def get_image_pipeline(image_pipeline_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetImagePipelineResponse, GetImagePipelineErrorBody]</code></summary>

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
result = client.getimagepipeline.with_raw_response.get_image_pipeline("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetImagePipelineResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetImagePipelineErrorBody
```

**Async**

```python
result = await async_client.getimagepipeline.with_raw_response.get_image_pipeline("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetImagePipelineResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetImagePipelineErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[GetImagePipelineResponse](amazon_ec2_image_builder/models/get_image_pipeline_response.py), [GetImagePipelineErrorBody](amazon_ec2_image_builder/errors/get_image_pipeline_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetImagePipelineResponse](amazon_ec2_image_builder/models/get_image_pipeline_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetImagePipelineErrorBody](amazon_ec2_image_builder/errors/get_image_pipeline_error.py)</code>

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
<summary><code>def get_image_policy(image_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetImagePolicyResponse, GetImagePolicyErrorBody]</code></summary>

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
result = client.getimagepolicy.with_raw_response.get_image_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetImagePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetImagePolicyErrorBody
```

**Async**

```python
result = await async_client.getimagepolicy.with_raw_response.get_image_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetImagePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetImagePolicyErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[GetImagePolicyResponse](amazon_ec2_image_builder/models/get_image_policy_response.py), [GetImagePolicyErrorBody](amazon_ec2_image_builder/errors/get_image_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetImagePolicyResponse](amazon_ec2_image_builder/models/get_image_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetImagePolicyErrorBody](amazon_ec2_image_builder/errors/get_image_policy_error.py)</code>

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
<summary><code>def get_image_recipe(image_recipe_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetImageRecipeResponse, GetImageRecipeErrorBody]</code></summary>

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
result = client.getimagerecipe.with_raw_response.get_image_recipe("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetImageRecipeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetImageRecipeErrorBody
```

**Async**

```python
result = await async_client.getimagerecipe.with_raw_response.get_image_recipe("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetImageRecipeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetImageRecipeErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[GetImageRecipeResponse](amazon_ec2_image_builder/models/get_image_recipe_response.py), [GetImageRecipeErrorBody](amazon_ec2_image_builder/errors/get_image_recipe_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetImageRecipeResponse](amazon_ec2_image_builder/models/get_image_recipe_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetImageRecipeErrorBody](amazon_ec2_image_builder/errors/get_image_recipe_error.py)</code>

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
<summary><code>def get_image_recipe_policy(image_recipe_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetImageRecipePolicyResponse, GetImageRecipePolicyErrorBody]</code></summary>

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
result = client.getimagerecipepolicy.with_raw_response.get_image_recipe_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetImageRecipePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetImageRecipePolicyErrorBody
```

**Async**

```python
result = await async_client.getimagerecipepolicy.with_raw_response.get_image_recipe_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetImageRecipePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetImageRecipePolicyErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[GetImageRecipePolicyResponse](amazon_ec2_image_builder/models/get_image_recipe_policy_response.py), [GetImageRecipePolicyErrorBody](amazon_ec2_image_builder/errors/get_image_recipe_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetImageRecipePolicyResponse](amazon_ec2_image_builder/models/get_image_recipe_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetImageRecipePolicyErrorBody](amazon_ec2_image_builder/errors/get_image_recipe_policy_error.py)</code>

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
<summary><code>def get_infrastructure_configuration(infrastructure_configuration_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetInfrastructureConfigurationResponse, GetInfrastructureConfigurationErrorBody]</code></summary>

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
result = client.getinfrastructureconfiguration.with_raw_response.get_infrastructure_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetInfrastructureConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInfrastructureConfigurationErrorBody
```

**Async**

```python
result = await async_client.getinfrastructureconfiguration.with_raw_response.get_infrastructure_configuration(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetInfrastructureConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInfrastructureConfigurationErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[GetInfrastructureConfigurationResponse](amazon_ec2_image_builder/models/get_infrastructure_configuration_response.py), [GetInfrastructureConfigurationErrorBody](amazon_ec2_image_builder/errors/get_infrastructure_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetInfrastructureConfigurationResponse](amazon_ec2_image_builder/models/get_infrastructure_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetInfrastructureConfigurationErrorBody](amazon_ec2_image_builder/errors/get_infrastructure_configuration_error.py)</code>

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
<summary><code>def get_workflow_execution(workflow_execution_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetWorkflowExecutionResponse, GetWorkflowExecutionErrorBody]</code></summary>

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
result = client.getworkflowexecution.with_raw_response.get_workflow_execution("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetWorkflowExecutionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWorkflowExecutionErrorBody
```

**Async**

```python
result = await async_client.getworkflowexecution.with_raw_response.get_workflow_execution("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetWorkflowExecutionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWorkflowExecutionErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[GetWorkflowExecutionResponse](amazon_ec2_image_builder/models/get_workflow_execution_response.py), [GetWorkflowExecutionErrorBody](amazon_ec2_image_builder/errors/get_workflow_execution_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetWorkflowExecutionResponse](amazon_ec2_image_builder/models/get_workflow_execution_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetWorkflowExecutionErrorBody](amazon_ec2_image_builder/errors/get_workflow_execution_error.py)</code>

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
<summary><code>def get_workflow_step_execution(step_execution_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetWorkflowStepExecutionResponse, GetWorkflowStepExecutionErrorBody]</code></summary>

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
result = client.getworkflowstepexecution.with_raw_response.get_workflow_step_execution("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetWorkflowStepExecutionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWorkflowStepExecutionErrorBody
```

**Async**

```python
result = await async_client.getworkflowstepexecution.with_raw_response.get_workflow_step_execution(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetWorkflowStepExecutionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWorkflowStepExecutionErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[GetWorkflowStepExecutionResponse](amazon_ec2_image_builder/models/get_workflow_step_execution_response.py), [GetWorkflowStepExecutionErrorBody](amazon_ec2_image_builder/errors/get_workflow_step_execution_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetWorkflowStepExecutionResponse](amazon_ec2_image_builder/models/get_workflow_step_execution_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetWorkflowStepExecutionErrorBody](amazon_ec2_image_builder/errors/get_workflow_step_execution_error.py)</code>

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
<summary><code>def import_component(*, body: ImportComponentRequest | ImportComponentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ImportComponentResponse, ImportComponentErrorBody]</code></summary>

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
result = client.importcomponent.with_raw_response.import_component(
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
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ImportComponentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportComponentErrorBody
```

**Async**

```python
result = await async_client.importcomponent.with_raw_response.import_component(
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
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ImportComponentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportComponentErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[ImportComponentResponse](amazon_ec2_image_builder/models/import_component_response.py), [ImportComponentErrorBody](amazon_ec2_image_builder/errors/import_component_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ImportComponentResponse](amazon_ec2_image_builder/models/import_component_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ImportComponentErrorBody](amazon_ec2_image_builder/errors/import_component_error.py)</code>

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
<summary><code>def import_vm_image(*, body: ImportVmImageRequest | ImportVmImageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ImportVmImageResponse, ImportVmImageErrorBody]</code></summary>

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
result = client.importvmimage.with_raw_response.import_vm_image(
    body=ImportVmImageRequest(
        name="my-example-imported-image",
        semantic_version="1.0.0",
        platform=PlatformEc2ImageBuilderImportvmimageApi.LINUX,
        os_version="Amazon Linux 2",
        vm_import_task_id="import-ami-1234567890abcdef0",
        client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE00000",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ImportVmImageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportVmImageErrorBody
```

**Async**

```python
result = await async_client.importvmimage.with_raw_response.import_vm_image(
    body=ImportVmImageRequest(
        name="my-example-imported-image",
        semantic_version="1.0.0",
        platform=PlatformEc2ImageBuilderImportvmimageApi.LINUX,
        os_version="Amazon Linux 2",
        vm_import_task_id="import-ami-1234567890abcdef0",
        client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE00000",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ImportVmImageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportVmImageErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[ImportVmImageResponse](amazon_ec2_image_builder/models/import_vm_image_response.py), [ImportVmImageErrorBody](amazon_ec2_image_builder/errors/import_vm_image_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ImportVmImageResponse](amazon_ec2_image_builder/models/import_vm_image_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ImportVmImageErrorBody](amazon_ec2_image_builder/errors/import_vm_image_error.py)</code>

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
<summary><code>def list_components(*, body: ListComponentsRequest | ListComponentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListComponentsResponse, ListComponentsErrorBody]</code></summary>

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
result = client.list_components.with_raw_response.list_components(
    body=ListComponentsRequest(owner=Owner.SELF, filters=[Filter(name="platform", values=["Linux"])])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListComponentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListComponentsErrorBody
```

**Async**

```python
result = await async_client.list_components.with_raw_response.list_components(
    body=ListComponentsRequest(owner=Owner.SELF, filters=[Filter(name="platform", values=["Linux"])])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListComponentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListComponentsErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[ListComponentsResponse](amazon_ec2_image_builder/models/list_components_response.py), [ListComponentsErrorBody](amazon_ec2_image_builder/errors/list_components_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListComponentsResponse](amazon_ec2_image_builder/models/list_components_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListComponentsErrorBody](amazon_ec2_image_builder/errors/list_components_error.py)</code>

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
<summary><code>def list_images(*, body: ListImagesRequest | ListImagesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListImagesResponse, ListImagesErrorBody]</code></summary>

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
result = client.list_images.with_raw_response.list_images(
    body=ListImagesRequest(owner=OwnerEc2ImageBuilderListImagesApi.SELF, by_name=False)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListImagesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListImagesErrorBody
```

**Async**

```python
result = await async_client.list_images.with_raw_response.list_images(
    body=ListImagesRequest(owner=OwnerEc2ImageBuilderListImagesApi.SELF, by_name=False)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListImagesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListImagesErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[ListImagesResponse](amazon_ec2_image_builder/models/list_images_response.py), [ListImagesErrorBody](amazon_ec2_image_builder/errors/list_images_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListImagesResponse](amazon_ec2_image_builder/models/list_images_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListImagesErrorBody](amazon_ec2_image_builder/errors/list_images_error.py)</code>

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
<summary><code>def list_component_build_versions(*, body: ListComponentBuildVersionsRequest | ListComponentBuildVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListComponentBuildVersionsResponse, ListComponentBuildVersionsErrorBody]</code></summary>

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
result = client.listcomponentbuildversions.with_raw_response.list_component_build_versions(
    body=ListComponentBuildVersionsRequest(
        component_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-component/1.0.0"
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListComponentBuildVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListComponentBuildVersionsErrorBody
```

**Async**

```python
result = await async_client.listcomponentbuildversions.with_raw_response.list_component_build_versions(
    body=ListComponentBuildVersionsRequest(
        component_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:component/my-example-component/1.0.0"
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListComponentBuildVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListComponentBuildVersionsErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[ListComponentBuildVersionsResponse](amazon_ec2_image_builder/models/list_component_build_versions_response.py), [ListComponentBuildVersionsErrorBody](amazon_ec2_image_builder/errors/list_component_build_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListComponentBuildVersionsResponse](amazon_ec2_image_builder/models/list_component_build_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListComponentBuildVersionsErrorBody](amazon_ec2_image_builder/errors/list_component_build_versions_error.py)</code>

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
<summary><code>def list_container_recipes(*, body: ListContainerRecipesRequest | ListContainerRecipesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListContainerRecipesResponse, ListContainerRecipesErrorBody]</code></summary>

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
result = client.listcontainerrecipes.with_raw_response.list_container_recipes(
    body=ListContainerRecipesRequest(owner=OwnerEc2ImageBuilderListcontainerrecipesApi.SELF)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListContainerRecipesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListContainerRecipesErrorBody
```

**Async**

```python
result = await async_client.listcontainerrecipes.with_raw_response.list_container_recipes(
    body=ListContainerRecipesRequest(owner=OwnerEc2ImageBuilderListcontainerrecipesApi.SELF)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListContainerRecipesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListContainerRecipesErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[ListContainerRecipesResponse](amazon_ec2_image_builder/models/list_container_recipes_response.py), [ListContainerRecipesErrorBody](amazon_ec2_image_builder/errors/list_container_recipes_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListContainerRecipesResponse](amazon_ec2_image_builder/models/list_container_recipes_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListContainerRecipesErrorBody](amazon_ec2_image_builder/errors/list_container_recipes_error.py)</code>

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
<summary><code>def list_distribution_configurations(*, body: ListDistributionConfigurationsRequest | ListDistributionConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDistributionConfigurationsResponse, ListDistributionConfigurationsErrorBody]</code></summary>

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
result = client.listdistributionconfigurations.with_raw_response.list_distribution_configurations(
    body=ListDistributionConfigurationsRequest(
        filters=[Filter(name="name", values=["my-example-distribution-configuration"])]
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDistributionConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDistributionConfigurationsErrorBody
```

**Async**

```python
result = await async_client.listdistributionconfigurations.with_raw_response.list_distribution_configurations(
    body=ListDistributionConfigurationsRequest(
        filters=[Filter(name="name", values=["my-example-distribution-configuration"])]
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDistributionConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDistributionConfigurationsErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[ListDistributionConfigurationsResponse](amazon_ec2_image_builder/models/list_distribution_configurations_response.py), [ListDistributionConfigurationsErrorBody](amazon_ec2_image_builder/errors/list_distribution_configurations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDistributionConfigurationsResponse](amazon_ec2_image_builder/models/list_distribution_configurations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDistributionConfigurationsErrorBody](amazon_ec2_image_builder/errors/list_distribution_configurations_error.py)</code>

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
<summary><code>def list_image_build_versions(*, body: ListImageBuildVersionsRequest | ListImageBuildVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListImageBuildVersionsResponse, ListImageBuildVersionsErrorBody]</code></summary>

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
result = client.listimagebuildversions.with_raw_response.list_image_build_versions(
    body=ListImageBuildVersionsRequest(
        image_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0"
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListImageBuildVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListImageBuildVersionsErrorBody
```

**Async**

```python
result = await async_client.listimagebuildversions.with_raw_response.list_image_build_versions(
    body=ListImageBuildVersionsRequest(
        image_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0"
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListImageBuildVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListImageBuildVersionsErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[ListImageBuildVersionsResponse](amazon_ec2_image_builder/models/list_image_build_versions_response.py), [ListImageBuildVersionsErrorBody](amazon_ec2_image_builder/errors/list_image_build_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListImageBuildVersionsResponse](amazon_ec2_image_builder/models/list_image_build_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListImageBuildVersionsErrorBody](amazon_ec2_image_builder/errors/list_image_build_versions_error.py)</code>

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
<summary><code>def list_image_packages(*, body: ListImagePackagesRequest | ListImagePackagesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListImagePackagesResponse, ListImagePackagesErrorBody]</code></summary>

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
result = client.listimagepackages.with_raw_response.list_image_packages(
    body=ListImagePackagesRequest(
        image_build_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListImagePackagesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListImagePackagesErrorBody
```

**Async**

```python
result = await async_client.listimagepackages.with_raw_response.list_image_packages(
    body=ListImagePackagesRequest(
        image_build_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListImagePackagesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListImagePackagesErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[ListImagePackagesResponse](amazon_ec2_image_builder/models/list_image_packages_response.py), [ListImagePackagesErrorBody](amazon_ec2_image_builder/errors/list_image_packages_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListImagePackagesResponse](amazon_ec2_image_builder/models/list_image_packages_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListImagePackagesErrorBody](amazon_ec2_image_builder/errors/list_image_packages_error.py)</code>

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
<summary><code>def list_image_pipeline_images(*, body: ListImagePipelineImagesRequest | ListImagePipelineImagesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListImagePipelineImagesResponse, ListImagePipelineImagesErrorBody]</code></summary>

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
result = client.listimagepipelineimages.with_raw_response.list_image_pipeline_images(
    body=ListImagePipelineImagesRequest(
        image_pipeline_arn="arn:aws:imagebuilder:us-west-2:111122223333:image-pipeline/my-example-pipeline"
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListImagePipelineImagesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListImagePipelineImagesErrorBody
```

**Async**

```python
result = await async_client.listimagepipelineimages.with_raw_response.list_image_pipeline_images(
    body=ListImagePipelineImagesRequest(
        image_pipeline_arn="arn:aws:imagebuilder:us-west-2:111122223333:image-pipeline/my-example-pipeline"
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListImagePipelineImagesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListImagePipelineImagesErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[ListImagePipelineImagesResponse](amazon_ec2_image_builder/models/list_image_pipeline_images_response.py), [ListImagePipelineImagesErrorBody](amazon_ec2_image_builder/errors/list_image_pipeline_images_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListImagePipelineImagesResponse](amazon_ec2_image_builder/models/list_image_pipeline_images_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListImagePipelineImagesErrorBody](amazon_ec2_image_builder/errors/list_image_pipeline_images_error.py)</code>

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
<summary><code>def list_image_pipelines(*, body: ListImagePipelinesRequest | ListImagePipelinesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListImagePipelinesResponse, ListImagePipelinesErrorBody]</code></summary>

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
result = client.listimagepipelines.with_raw_response.list_image_pipelines(
    body=ListImagePipelinesRequest(filters=[Filter(name="name", values=["my-example-pipeline"])])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListImagePipelinesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListImagePipelinesErrorBody
```

**Async**

```python
result = await async_client.listimagepipelines.with_raw_response.list_image_pipelines(
    body=ListImagePipelinesRequest(filters=[Filter(name="name", values=["my-example-pipeline"])])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListImagePipelinesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListImagePipelinesErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[ListImagePipelinesResponse](amazon_ec2_image_builder/models/list_image_pipelines_response.py), [ListImagePipelinesErrorBody](amazon_ec2_image_builder/errors/list_image_pipelines_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListImagePipelinesResponse](amazon_ec2_image_builder/models/list_image_pipelines_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListImagePipelinesErrorBody](amazon_ec2_image_builder/errors/list_image_pipelines_error.py)</code>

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
<summary><code>def list_image_recipes(*, body: ListImageRecipesRequest | ListImageRecipesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListImageRecipesResponse, ListImageRecipesErrorBody]</code></summary>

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
result = client.listimagerecipes.with_raw_response.list_image_recipes(
    body=ListImageRecipesRequest(owner=OwnerEc2ImageBuilderListimagerecipesApi.SELF)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListImageRecipesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListImageRecipesErrorBody
```

**Async**

```python
result = await async_client.listimagerecipes.with_raw_response.list_image_recipes(
    body=ListImageRecipesRequest(owner=OwnerEc2ImageBuilderListimagerecipesApi.SELF)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListImageRecipesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListImageRecipesErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[ListImageRecipesResponse](amazon_ec2_image_builder/models/list_image_recipes_response.py), [ListImageRecipesErrorBody](amazon_ec2_image_builder/errors/list_image_recipes_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListImageRecipesResponse](amazon_ec2_image_builder/models/list_image_recipes_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListImageRecipesErrorBody](amazon_ec2_image_builder/errors/list_image_recipes_error.py)</code>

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
<summary><code>def list_image_scan_finding_aggregations(*, body: ListImageScanFindingAggregationsRequest | ListImageScanFindingAggregationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListImageScanFindingAggregationsResponse, ListImageScanFindingAggregationsErrorBody]</code></summary>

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
result = client.listimagescanfindingaggregations.with_raw_response.list_image_scan_finding_aggregations(
    body=ListImageScanFindingAggregationsRequest(
        filter=Filter(
            name="imagePipelineArn",
            values=["arn:aws:imagebuilder:us-west-2:111122223333:image-pipeline/my-example-pipeline"],
        ),
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListImageScanFindingAggregationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListImageScanFindingAggregationsErrorBody
```

**Async**

```python
result = await async_client.listimagescanfindingaggregations.with_raw_response.list_image_scan_finding_aggregations(
    body=ListImageScanFindingAggregationsRequest(
        filter=Filter(
            name="imagePipelineArn",
            values=["arn:aws:imagebuilder:us-west-2:111122223333:image-pipeline/my-example-pipeline"],
        ),
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListImageScanFindingAggregationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListImageScanFindingAggregationsErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[ListImageScanFindingAggregationsResponse](amazon_ec2_image_builder/models/list_image_scan_finding_aggregations_response.py), [ListImageScanFindingAggregationsErrorBody](amazon_ec2_image_builder/errors/list_image_scan_finding_aggregations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListImageScanFindingAggregationsResponse](amazon_ec2_image_builder/models/list_image_scan_finding_aggregations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListImageScanFindingAggregationsErrorBody](amazon_ec2_image_builder/errors/list_image_scan_finding_aggregations_error.py)</code>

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
<summary><code>def list_image_scan_findings(*, body: ListImageScanFindingsRequest | ListImageScanFindingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListImageScanFindingsResponse, ListImageScanFindingsErrorBody]</code></summary>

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
result = client.listimagescanfindings.with_raw_response.list_image_scan_findings(
    body=ListImageScanFindingsRequest(
        filters=[
            ImageScanFindingsFilter(
                name="imageBuildVersionArn",
                values=["arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"],
            ),
        ],
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListImageScanFindingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListImageScanFindingsErrorBody
```

**Async**

```python
result = await async_client.listimagescanfindings.with_raw_response.list_image_scan_findings(
    body=ListImageScanFindingsRequest(
        filters=[
            ImageScanFindingsFilter(
                name="imageBuildVersionArn",
                values=["arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"],
            ),
        ],
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListImageScanFindingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListImageScanFindingsErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[ListImageScanFindingsResponse](amazon_ec2_image_builder/models/list_image_scan_findings_response.py), [ListImageScanFindingsErrorBody](amazon_ec2_image_builder/errors/list_image_scan_findings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListImageScanFindingsResponse](amazon_ec2_image_builder/models/list_image_scan_findings_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListImageScanFindingsErrorBody](amazon_ec2_image_builder/errors/list_image_scan_findings_error.py)</code>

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
<summary><code>def list_infrastructure_configurations(*, body: ListInfrastructureConfigurationsRequest | ListInfrastructureConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListInfrastructureConfigurationsResponse, ListInfrastructureConfigurationsErrorBody]</code></summary>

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
result = client.listinfrastructureconfigurations.with_raw_response.list_infrastructure_configurations(
    body=ListInfrastructureConfigurationsRequest(
        filters=[Filter(name="name", values=["my-example-infrastructure-configuration"])]
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListInfrastructureConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInfrastructureConfigurationsErrorBody
```

**Async**

```python
result = await async_client.listinfrastructureconfigurations.with_raw_response.list_infrastructure_configurations(
    body=ListInfrastructureConfigurationsRequest(
        filters=[Filter(name="name", values=["my-example-infrastructure-configuration"])]
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListInfrastructureConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInfrastructureConfigurationsErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[ListInfrastructureConfigurationsResponse](amazon_ec2_image_builder/models/list_infrastructure_configurations_response.py), [ListInfrastructureConfigurationsErrorBody](amazon_ec2_image_builder/errors/list_infrastructure_configurations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListInfrastructureConfigurationsResponse](amazon_ec2_image_builder/models/list_infrastructure_configurations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListInfrastructureConfigurationsErrorBody](amazon_ec2_image_builder/errors/list_infrastructure_configurations_error.py)</code>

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
<summary><code>def list_workflow_executions(*, body: ListWorkflowExecutionsRequest | ListWorkflowExecutionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListWorkflowExecutionsResponse, ListWorkflowExecutionsErrorBody]</code></summary>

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
result = client.listworkflowexecutions.with_raw_response.list_workflow_executions(
    body=ListWorkflowExecutionsRequest(
        image_build_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListWorkflowExecutionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkflowExecutionsErrorBody
```

**Async**

```python
result = await async_client.listworkflowexecutions.with_raw_response.list_workflow_executions(
    body=ListWorkflowExecutionsRequest(
        image_build_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListWorkflowExecutionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkflowExecutionsErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[ListWorkflowExecutionsResponse](amazon_ec2_image_builder/models/list_workflow_executions_response.py), [ListWorkflowExecutionsErrorBody](amazon_ec2_image_builder/errors/list_workflow_executions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListWorkflowExecutionsResponse](amazon_ec2_image_builder/models/list_workflow_executions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListWorkflowExecutionsErrorBody](amazon_ec2_image_builder/errors/list_workflow_executions_error.py)</code>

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
<summary><code>def list_workflow_step_executions(*, body: ListWorkflowStepExecutionsRequest | ListWorkflowStepExecutionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListWorkflowStepExecutionsResponse, ListWorkflowStepExecutionsErrorBody]</code></summary>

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
result = client.listworkflowstepexecutions.with_raw_response.list_workflow_step_executions(
    body=ListWorkflowStepExecutionsRequest(workflow_execution_id="wf-165b1cb6-3a62-4618-a021-94ddcbe32908")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListWorkflowStepExecutionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkflowStepExecutionsErrorBody
```

**Async**

```python
result = await async_client.listworkflowstepexecutions.with_raw_response.list_workflow_step_executions(
    body=ListWorkflowStepExecutionsRequest(workflow_execution_id="wf-165b1cb6-3a62-4618-a021-94ddcbe32908")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListWorkflowStepExecutionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkflowStepExecutionsErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[ListWorkflowStepExecutionsResponse](amazon_ec2_image_builder/models/list_workflow_step_executions_response.py), [ListWorkflowStepExecutionsErrorBody](amazon_ec2_image_builder/errors/list_workflow_step_executions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListWorkflowStepExecutionsResponse](amazon_ec2_image_builder/models/list_workflow_step_executions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListWorkflowStepExecutionsErrorBody](amazon_ec2_image_builder/errors/list_workflow_step_executions_error.py)</code>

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
<summary><code>def cancel_lifecycle_execution(*, body: CancelLifecycleExecutionRequest | CancelLifecycleExecutionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CancelLifecycleExecutionResponse, CancelLifecycleExecutionErrorBody]</code></summary>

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
result = client.operations.with_raw_response.cancel_lifecycle_execution(
    body=CancelLifecycleExecutionRequest(
        lifecycle_execution_id="lce-401aefc3-a829-46f6-8fc2-91497988a503",
        client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE97531",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelLifecycleExecutionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelLifecycleExecutionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.cancel_lifecycle_execution(
    body=CancelLifecycleExecutionRequest(
        lifecycle_execution_id="lce-401aefc3-a829-46f6-8fc2-91497988a503",
        client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE97531",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelLifecycleExecutionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelLifecycleExecutionErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[CancelLifecycleExecutionResponse](amazon_ec2_image_builder/models/cancel_lifecycle_execution_response.py), [CancelLifecycleExecutionErrorBody](amazon_ec2_image_builder/errors/cancel_lifecycle_execution_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CancelLifecycleExecutionResponse](amazon_ec2_image_builder/models/cancel_lifecycle_execution_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CancelLifecycleExecutionErrorBody](amazon_ec2_image_builder/errors/cancel_lifecycle_execution_error.py)</code>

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
<summary><code>def create_lifecycle_policy(*, body: CreateLifecyclePolicyRequest | CreateLifecyclePolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateLifecyclePolicyResponse, CreateLifecyclePolicyErrorBody]</code></summary>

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
result = client.operations.with_raw_response.create_lifecycle_policy(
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
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateLifecyclePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLifecyclePolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_lifecycle_policy(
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
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateLifecyclePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLifecyclePolicyErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[CreateLifecyclePolicyResponse](amazon_ec2_image_builder/models/create_lifecycle_policy_response.py), [CreateLifecyclePolicyErrorBody](amazon_ec2_image_builder/errors/create_lifecycle_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateLifecyclePolicyResponse](amazon_ec2_image_builder/models/create_lifecycle_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateLifecyclePolicyErrorBody](amazon_ec2_image_builder/errors/create_lifecycle_policy_error.py)</code>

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
<summary><code>def create_workflow(*, body: CreateWorkflowRequest | CreateWorkflowRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateWorkflowResponse, CreateWorkflowErrorBody]</code></summary>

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
result = client.operations.with_raw_response.create_workflow(
    body=CreateWorkflowRequest(
        name="my-example-workflow",
        semantic_version="1.0.0",
        description="Workflow to build an AMI",
        data="name: my-example-workflow\ndescription: Workflow to build an AMI\nschemaVersion: 1.0\nsteps:\n  - name: LaunchBuildInstance\n    action: LaunchInstance\n    onFailure: Abort\n    inputs:\n      waitFor: ssmAgent\n  - name: ApplyBuildComponents\n    action: ExecuteComponents\n    onFailure: Abort\n    inputs:\n      instanceId.$: $.stepOutputs.LaunchBuildInstance.instanceId\n  - name: CreateOutputAMI\n    action: CreateImage\n    onFailure: Abort\n    inputs:\n      instanceId.$: $.stepOutputs.LaunchBuildInstance.instanceId\n  - name: TerminateBuildInstance\n    action: TerminateInstance\n    onFailure: Continue\n    inputs:\n      instanceId.$: $.stepOutputs.LaunchBuildInstance.instanceId\n",
        client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE54321",
        type_=TypeCreateWorkflowRequest.BUILD,
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateWorkflowResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWorkflowErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_workflow(
    body=CreateWorkflowRequest(
        name="my-example-workflow",
        semantic_version="1.0.0",
        description="Workflow to build an AMI",
        data="name: my-example-workflow\ndescription: Workflow to build an AMI\nschemaVersion: 1.0\nsteps:\n  - name: LaunchBuildInstance\n    action: LaunchInstance\n    onFailure: Abort\n    inputs:\n      waitFor: ssmAgent\n  - name: ApplyBuildComponents\n    action: ExecuteComponents\n    onFailure: Abort\n    inputs:\n      instanceId.$: $.stepOutputs.LaunchBuildInstance.instanceId\n  - name: CreateOutputAMI\n    action: CreateImage\n    onFailure: Abort\n    inputs:\n      instanceId.$: $.stepOutputs.LaunchBuildInstance.instanceId\n  - name: TerminateBuildInstance\n    action: TerminateInstance\n    onFailure: Continue\n    inputs:\n      instanceId.$: $.stepOutputs.LaunchBuildInstance.instanceId\n",
        client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE54321",
        type_=TypeCreateWorkflowRequest.BUILD,
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateWorkflowResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWorkflowErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[CreateWorkflowResponse](amazon_ec2_image_builder/models/create_workflow_response.py), [CreateWorkflowErrorBody](amazon_ec2_image_builder/errors/create_workflow_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateWorkflowResponse](amazon_ec2_image_builder/models/create_workflow_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateWorkflowErrorBody](amazon_ec2_image_builder/errors/create_workflow_error.py)</code>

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
<summary><code>def delete_lifecycle_policy(lifecycle_policy_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteLifecyclePolicyResponse, DeleteLifecyclePolicyErrorBody]</code></summary>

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
result = client.operations.with_raw_response.delete_lifecycle_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteLifecyclePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLifecyclePolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_lifecycle_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteLifecyclePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLifecyclePolicyErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[DeleteLifecyclePolicyResponse](amazon_ec2_image_builder/models/delete_lifecycle_policy_response.py), [DeleteLifecyclePolicyErrorBody](amazon_ec2_image_builder/errors/delete_lifecycle_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteLifecyclePolicyResponse](amazon_ec2_image_builder/models/delete_lifecycle_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteLifecyclePolicyErrorBody](amazon_ec2_image_builder/errors/delete_lifecycle_policy_error.py)</code>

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
<summary><code>def delete_workflow(workflow_build_version_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteWorkflowResponse, DeleteWorkflowErrorBody]</code></summary>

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
result = client.operations.with_raw_response.delete_workflow("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteWorkflowResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWorkflowErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_workflow("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteWorkflowResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWorkflowErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[DeleteWorkflowResponse](amazon_ec2_image_builder/models/delete_workflow_response.py), [DeleteWorkflowErrorBody](amazon_ec2_image_builder/errors/delete_workflow_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteWorkflowResponse](amazon_ec2_image_builder/models/delete_workflow_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteWorkflowErrorBody](amazon_ec2_image_builder/errors/delete_workflow_error.py)</code>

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
<summary><code>def distribute_image(*, body: DistributeImageRequest | DistributeImageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DistributeImageResponse, DistributeImageErrorBody]</code></summary>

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
result = client.operations.with_raw_response.distribute_image(
    body=DistributeImageRequest(
        source_image="ami-1234567890abcdef0",
        distribution_configuration_arn="arn:aws:imagebuilder:us-west-2:111122223333:distribution-configuration/my-example-distribution-configuration",
        execution_role="arn:aws:iam::111122223333:role/aws-service-role/imagebuilder.amazonaws.com/AWSServiceRoleForImageBuilder",
        client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE86420",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DistributeImageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DistributeImageErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.distribute_image(
    body=DistributeImageRequest(
        source_image="ami-1234567890abcdef0",
        distribution_configuration_arn="arn:aws:imagebuilder:us-west-2:111122223333:distribution-configuration/my-example-distribution-configuration",
        execution_role="arn:aws:iam::111122223333:role/aws-service-role/imagebuilder.amazonaws.com/AWSServiceRoleForImageBuilder",
        client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE86420",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DistributeImageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DistributeImageErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[DistributeImageResponse](amazon_ec2_image_builder/models/distribute_image_response.py), [DistributeImageErrorBody](amazon_ec2_image_builder/errors/distribute_image_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DistributeImageResponse](amazon_ec2_image_builder/models/distribute_image_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DistributeImageErrorBody](amazon_ec2_image_builder/errors/distribute_image_error.py)</code>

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
<summary><code>def get_lifecycle_execution(lifecycle_execution_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetLifecycleExecutionResponse, GetLifecycleExecutionErrorBody]</code></summary>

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
result = client.operations.with_raw_response.get_lifecycle_execution("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetLifecycleExecutionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLifecycleExecutionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_lifecycle_execution("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetLifecycleExecutionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLifecycleExecutionErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[GetLifecycleExecutionResponse](amazon_ec2_image_builder/models/get_lifecycle_execution_response.py), [GetLifecycleExecutionErrorBody](amazon_ec2_image_builder/errors/get_lifecycle_execution_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetLifecycleExecutionResponse](amazon_ec2_image_builder/models/get_lifecycle_execution_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetLifecycleExecutionErrorBody](amazon_ec2_image_builder/errors/get_lifecycle_execution_error.py)</code>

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
<summary><code>def get_lifecycle_policy(lifecycle_policy_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetLifecyclePolicyResponse, GetLifecyclePolicyErrorBody]</code></summary>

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
result = client.operations.with_raw_response.get_lifecycle_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetLifecyclePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLifecyclePolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_lifecycle_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetLifecyclePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLifecyclePolicyErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[GetLifecyclePolicyResponse](amazon_ec2_image_builder/models/get_lifecycle_policy_response.py), [GetLifecyclePolicyErrorBody](amazon_ec2_image_builder/errors/get_lifecycle_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetLifecyclePolicyResponse](amazon_ec2_image_builder/models/get_lifecycle_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetLifecyclePolicyErrorBody](amazon_ec2_image_builder/errors/get_lifecycle_policy_error.py)</code>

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
<summary><code>def get_marketplace_resource(*, body: GetMarketplaceResourceRequest | GetMarketplaceResourceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetMarketplaceResourceResponse, GetMarketplaceResourceErrorBody]</code></summary>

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
result = client.operations.with_raw_response.get_marketplace_resource()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMarketplaceResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMarketplaceResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_marketplace_resource()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMarketplaceResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMarketplaceResourceErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[GetMarketplaceResourceResponse](amazon_ec2_image_builder/models/get_marketplace_resource_response.py), [GetMarketplaceResourceErrorBody](amazon_ec2_image_builder/errors/get_marketplace_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetMarketplaceResourceResponse](amazon_ec2_image_builder/models/get_marketplace_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetMarketplaceResourceErrorBody](amazon_ec2_image_builder/errors/get_marketplace_resource_error.py)</code>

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
<summary><code>def get_workflow(workflow_build_version_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetWorkflowResponse, GetWorkflowErrorBody]</code></summary>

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
result = client.operations.with_raw_response.get_workflow("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetWorkflowResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWorkflowErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_workflow("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetWorkflowResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWorkflowErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[GetWorkflowResponse](amazon_ec2_image_builder/models/get_workflow_response.py), [GetWorkflowErrorBody](amazon_ec2_image_builder/errors/get_workflow_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetWorkflowResponse](amazon_ec2_image_builder/models/get_workflow_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetWorkflowErrorBody](amazon_ec2_image_builder/errors/get_workflow_error.py)</code>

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
<summary><code>def import_disk_image(*, body: ImportDiskImageRequest | ImportDiskImageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ImportDiskImageResponse, ImportDiskImageErrorBody]</code></summary>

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
result = client.operations.with_raw_response.import_disk_image(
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
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ImportDiskImageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportDiskImageErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.import_disk_image(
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
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ImportDiskImageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportDiskImageErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[ImportDiskImageResponse](amazon_ec2_image_builder/models/import_disk_image_response.py), [ImportDiskImageErrorBody](amazon_ec2_image_builder/errors/import_disk_image_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ImportDiskImageResponse](amazon_ec2_image_builder/models/import_disk_image_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ImportDiskImageErrorBody](amazon_ec2_image_builder/errors/import_disk_image_error.py)</code>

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
<summary><code>def list_lifecycle_execution_resources(*, body: ListLifecycleExecutionResourcesRequest | ListLifecycleExecutionResourcesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListLifecycleExecutionResourcesResponse, ListLifecycleExecutionResourcesErrorBody]</code></summary>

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
result = client.operations.with_raw_response.list_lifecycle_execution_resources(
    body=ListLifecycleExecutionResourcesRequest(lifecycle_execution_id="lce-401aefc3-a829-46f6-8fc2-91497988a503")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListLifecycleExecutionResourcesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLifecycleExecutionResourcesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_lifecycle_execution_resources(
    body=ListLifecycleExecutionResourcesRequest(lifecycle_execution_id="lce-401aefc3-a829-46f6-8fc2-91497988a503")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListLifecycleExecutionResourcesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLifecycleExecutionResourcesErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[ListLifecycleExecutionResourcesResponse](amazon_ec2_image_builder/models/list_lifecycle_execution_resources_response.py), [ListLifecycleExecutionResourcesErrorBody](amazon_ec2_image_builder/errors/list_lifecycle_execution_resources_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListLifecycleExecutionResourcesResponse](amazon_ec2_image_builder/models/list_lifecycle_execution_resources_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListLifecycleExecutionResourcesErrorBody](amazon_ec2_image_builder/errors/list_lifecycle_execution_resources_error.py)</code>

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
<summary><code>def list_lifecycle_executions(*, body: ListLifecycleExecutionsRequest | ListLifecycleExecutionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListLifecycleExecutionsResponse, ListLifecycleExecutionsErrorBody]</code></summary>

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
result = client.operations.with_raw_response.list_lifecycle_executions(
    body=ListLifecycleExecutionsRequest(
        resource_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListLifecycleExecutionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLifecycleExecutionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_lifecycle_executions(
    body=ListLifecycleExecutionsRequest(
        resource_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1"
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListLifecycleExecutionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLifecycleExecutionsErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[ListLifecycleExecutionsResponse](amazon_ec2_image_builder/models/list_lifecycle_executions_response.py), [ListLifecycleExecutionsErrorBody](amazon_ec2_image_builder/errors/list_lifecycle_executions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListLifecycleExecutionsResponse](amazon_ec2_image_builder/models/list_lifecycle_executions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListLifecycleExecutionsErrorBody](amazon_ec2_image_builder/errors/list_lifecycle_executions_error.py)</code>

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
<summary><code>def list_lifecycle_policies(*, body: ListLifecyclePoliciesRequest | ListLifecyclePoliciesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListLifecyclePoliciesResponse, ListLifecyclePoliciesErrorBody]</code></summary>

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
result = client.operations.with_raw_response.list_lifecycle_policies(
    body=ListLifecyclePoliciesRequest(filters=[Filter(name="status", values=["ENABLED"])])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListLifecyclePoliciesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLifecyclePoliciesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_lifecycle_policies(
    body=ListLifecyclePoliciesRequest(filters=[Filter(name="status", values=["ENABLED"])])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListLifecyclePoliciesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLifecyclePoliciesErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[ListLifecyclePoliciesResponse](amazon_ec2_image_builder/models/list_lifecycle_policies_response.py), [ListLifecyclePoliciesErrorBody](amazon_ec2_image_builder/errors/list_lifecycle_policies_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListLifecyclePoliciesResponse](amazon_ec2_image_builder/models/list_lifecycle_policies_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListLifecyclePoliciesErrorBody](amazon_ec2_image_builder/errors/list_lifecycle_policies_error.py)</code>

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
<summary><code>def list_waiting_workflow_steps(*, body: ListWaitingWorkflowStepsRequest | ListWaitingWorkflowStepsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListWaitingWorkflowStepsResponse, ListWaitingWorkflowStepsErrorBody]</code></summary>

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
result = client.operations.with_raw_response.list_waiting_workflow_steps(
    body=ListWaitingWorkflowStepsRequest(max_results=25)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListWaitingWorkflowStepsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWaitingWorkflowStepsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_waiting_workflow_steps(
    body=ListWaitingWorkflowStepsRequest(max_results=25)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListWaitingWorkflowStepsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWaitingWorkflowStepsErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[ListWaitingWorkflowStepsResponse](amazon_ec2_image_builder/models/list_waiting_workflow_steps_response.py), [ListWaitingWorkflowStepsErrorBody](amazon_ec2_image_builder/errors/list_waiting_workflow_steps_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListWaitingWorkflowStepsResponse](amazon_ec2_image_builder/models/list_waiting_workflow_steps_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListWaitingWorkflowStepsErrorBody](amazon_ec2_image_builder/errors/list_waiting_workflow_steps_error.py)</code>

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
<summary><code>def list_workflow_build_versions(*, body: ListWorkflowBuildVersionsRequest | ListWorkflowBuildVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListWorkflowBuildVersionsResponse, ListWorkflowBuildVersionsErrorBody]</code></summary>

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
result = client.operations.with_raw_response.list_workflow_build_versions(
    body=ListWorkflowBuildVersionsRequest(
        workflow_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:workflow/build/my-example-workflow/1.0.0"
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListWorkflowBuildVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkflowBuildVersionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_workflow_build_versions(
    body=ListWorkflowBuildVersionsRequest(
        workflow_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:workflow/build/my-example-workflow/1.0.0"
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListWorkflowBuildVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkflowBuildVersionsErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[ListWorkflowBuildVersionsResponse](amazon_ec2_image_builder/models/list_workflow_build_versions_response.py), [ListWorkflowBuildVersionsErrorBody](amazon_ec2_image_builder/errors/list_workflow_build_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListWorkflowBuildVersionsResponse](amazon_ec2_image_builder/models/list_workflow_build_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListWorkflowBuildVersionsErrorBody](amazon_ec2_image_builder/errors/list_workflow_build_versions_error.py)</code>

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
<summary><code>def list_workflows(*, body: ListWorkflowsRequest | ListWorkflowsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListWorkflowsResponse, ListWorkflowsErrorBody]</code></summary>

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
result = client.operations.with_raw_response.list_workflows(
    body=ListWorkflowsRequest(owner=OwnerEc2ImageBuilderOperationsApi.SELF)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListWorkflowsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkflowsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_workflows(
    body=ListWorkflowsRequest(owner=OwnerEc2ImageBuilderOperationsApi.SELF)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListWorkflowsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkflowsErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[ListWorkflowsResponse](amazon_ec2_image_builder/models/list_workflows_response.py), [ListWorkflowsErrorBody](amazon_ec2_image_builder/errors/list_workflows_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListWorkflowsResponse](amazon_ec2_image_builder/models/list_workflows_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListWorkflowsErrorBody](amazon_ec2_image_builder/errors/list_workflows_error.py)</code>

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
<summary><code>def retry_image(*, body: RetryImageRequest | RetryImageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RetryImageResponse, RetryImageErrorBody]</code></summary>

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
result = client.operations.with_raw_response.retry_image(
    body=RetryImageRequest(
        image_build_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1",
        client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLEfffff",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RetryImageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RetryImageErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.retry_image(
    body=RetryImageRequest(
        image_build_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1",
        client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLEfffff",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RetryImageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RetryImageErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[RetryImageResponse](amazon_ec2_image_builder/models/retry_image_response.py), [RetryImageErrorBody](amazon_ec2_image_builder/errors/retry_image_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RetryImageResponse](amazon_ec2_image_builder/models/retry_image_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RetryImageErrorBody](amazon_ec2_image_builder/errors/retry_image_error.py)</code>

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
<summary><code>def send_workflow_step_action(*, body: SendWorkflowStepActionRequest | SendWorkflowStepActionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SendWorkflowStepActionResponse, SendWorkflowStepActionErrorBody]</code></summary>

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
result = client.operations.with_raw_response.send_workflow_step_action(
    body=SendWorkflowStepActionRequest(
        step_execution_id="step-8eb24d7a-036e-46b5-94a3-90a5d8b5ac4a",
        image_build_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-wait-recipe/1.0.0/1",
        action=Action.STOP,
        client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE67890",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SendWorkflowStepActionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendWorkflowStepActionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.send_workflow_step_action(
    body=SendWorkflowStepActionRequest(
        step_execution_id="step-8eb24d7a-036e-46b5-94a3-90a5d8b5ac4a",
        image_build_version_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-wait-recipe/1.0.0/1",
        action=Action.STOP,
        client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE67890",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SendWorkflowStepActionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendWorkflowStepActionErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[SendWorkflowStepActionResponse](amazon_ec2_image_builder/models/send_workflow_step_action_response.py), [SendWorkflowStepActionErrorBody](amazon_ec2_image_builder/errors/send_workflow_step_action_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SendWorkflowStepActionResponse](amazon_ec2_image_builder/models/send_workflow_step_action_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[SendWorkflowStepActionErrorBody](amazon_ec2_image_builder/errors/send_workflow_step_action_error.py)</code>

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
<summary><code>def start_resource_state_update(*, body: StartResourceStateUpdateRequest | StartResourceStateUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartResourceStateUpdateResponse, StartResourceStateUpdateErrorBody]</code></summary>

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
result = client.operations.with_raw_response.start_resource_state_update(
    body=StartResourceStateUpdateRequest(
        resource_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1",
        state=ResourceState(status=StatusResourceState.DEPRECATED),
        execution_role="arn:aws:iam::111122223333:role/my-example-state-update-role",
        include_resources=ResourceStateUpdateIncludeResources(amis=True),
        update_at=datetime(2026, 9, 11, 21, 20, 0, tzinfo=timezone.utc),
        client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE24680",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartResourceStateUpdateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartResourceStateUpdateErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_resource_state_update(
    body=StartResourceStateUpdateRequest(
        resource_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1",
        state=ResourceState(status=StatusResourceState.DEPRECATED),
        execution_role="arn:aws:iam::111122223333:role/my-example-state-update-role",
        include_resources=ResourceStateUpdateIncludeResources(amis=True),
        update_at=datetime(2026, 9, 11, 21, 20, 0, tzinfo=timezone.utc),
        client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE24680",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartResourceStateUpdateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartResourceStateUpdateErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[StartResourceStateUpdateResponse](amazon_ec2_image_builder/models/start_resource_state_update_response.py), [StartResourceStateUpdateErrorBody](amazon_ec2_image_builder/errors/start_resource_state_update_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartResourceStateUpdateResponse](amazon_ec2_image_builder/models/start_resource_state_update_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartResourceStateUpdateErrorBody](amazon_ec2_image_builder/errors/start_resource_state_update_error.py)</code>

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
<summary><code>def update_lifecycle_policy(*, body: UpdateLifecyclePolicyRequest | UpdateLifecyclePolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateLifecyclePolicyResponse, UpdateLifecyclePolicyErrorBody]</code></summary>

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
result = client.operations.with_raw_response.update_lifecycle_policy(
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
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateLifecyclePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLifecyclePolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_lifecycle_policy(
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
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateLifecyclePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLifecyclePolicyErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[UpdateLifecyclePolicyResponse](amazon_ec2_image_builder/models/update_lifecycle_policy_response.py), [UpdateLifecyclePolicyErrorBody](amazon_ec2_image_builder/errors/update_lifecycle_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateLifecyclePolicyResponse](amazon_ec2_image_builder/models/update_lifecycle_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateLifecyclePolicyErrorBody](amazon_ec2_image_builder/errors/update_lifecycle_policy_error.py)</code>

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
<summary><code>def put_component_policy(*, body: PutComponentPolicyRequest | PutComponentPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PutComponentPolicyResponse, PutComponentPolicyErrorBody]</code></summary>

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
result = client.putcomponentpolicy.with_raw_response.put_component_policy(
    body=PutComponentPolicyRequest(
        component_arn="arn:aws:imagebuilder:us-west-2:111122223333:component/my-shared-component/1.0.0/1",
        policy="{\"Version\": \"2012-10-17\", \"Statement\": [{\"Effect\": \"Allow\", \"Principal\": {\"AWS\": \"arn:aws:iam::444455556666:root\"}, \"Action\": [\"imagebuilder:GetComponent\", \"imagebuilder:ListComponents\"], \"Resource\": [\"arn:aws:imagebuilder:us-west-2:111122223333:component/my-shared-component/1.0.0/1\"]}]}",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutComponentPolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutComponentPolicyErrorBody
```

**Async**

```python
result = await async_client.putcomponentpolicy.with_raw_response.put_component_policy(
    body=PutComponentPolicyRequest(
        component_arn="arn:aws:imagebuilder:us-west-2:111122223333:component/my-shared-component/1.0.0/1",
        policy="{\"Version\": \"2012-10-17\", \"Statement\": [{\"Effect\": \"Allow\", \"Principal\": {\"AWS\": \"arn:aws:iam::444455556666:root\"}, \"Action\": [\"imagebuilder:GetComponent\", \"imagebuilder:ListComponents\"], \"Resource\": [\"arn:aws:imagebuilder:us-west-2:111122223333:component/my-shared-component/1.0.0/1\"]}]}",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutComponentPolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutComponentPolicyErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[PutComponentPolicyResponse](amazon_ec2_image_builder/models/put_component_policy_response.py), [PutComponentPolicyErrorBody](amazon_ec2_image_builder/errors/put_component_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PutComponentPolicyResponse](amazon_ec2_image_builder/models/put_component_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutComponentPolicyErrorBody](amazon_ec2_image_builder/errors/put_component_policy_error.py)</code>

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
<summary><code>def put_container_recipe_policy(*, body: PutContainerRecipePolicyRequest | PutContainerRecipePolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PutContainerRecipePolicyResponse, PutContainerRecipePolicyErrorBody]</code></summary>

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
result = client.putcontainerrecipepolicy.with_raw_response.put_container_recipe_policy(
    body=PutContainerRecipePolicyRequest(
        container_recipe_arn="arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe-shared/1.0.0",
        policy="{\"Version\": \"2012-10-17\", \"Statement\": [{\"Sid\": \"AllowSharedAccountContainerRecipeAccess\", \"Effect\": \"Allow\", \"Principal\": {\"AWS\": \"arn:aws:iam::444455556666:root\"}, \"Action\": [\"imagebuilder:GetContainerRecipe\", \"imagebuilder:ListContainerRecipes\"], \"Resource\": \"arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe-shared/1.0.0\"}]}",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutContainerRecipePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutContainerRecipePolicyErrorBody
```

**Async**

```python
result = await async_client.putcontainerrecipepolicy.with_raw_response.put_container_recipe_policy(
    body=PutContainerRecipePolicyRequest(
        container_recipe_arn="arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe-shared/1.0.0",
        policy="{\"Version\": \"2012-10-17\", \"Statement\": [{\"Sid\": \"AllowSharedAccountContainerRecipeAccess\", \"Effect\": \"Allow\", \"Principal\": {\"AWS\": \"arn:aws:iam::444455556666:root\"}, \"Action\": [\"imagebuilder:GetContainerRecipe\", \"imagebuilder:ListContainerRecipes\"], \"Resource\": \"arn:aws:imagebuilder:us-west-2:111122223333:container-recipe/my-example-container-recipe-shared/1.0.0\"}]}",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutContainerRecipePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutContainerRecipePolicyErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[PutContainerRecipePolicyResponse](amazon_ec2_image_builder/models/put_container_recipe_policy_response.py), [PutContainerRecipePolicyErrorBody](amazon_ec2_image_builder/errors/put_container_recipe_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PutContainerRecipePolicyResponse](amazon_ec2_image_builder/models/put_container_recipe_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutContainerRecipePolicyErrorBody](amazon_ec2_image_builder/errors/put_container_recipe_policy_error.py)</code>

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
<summary><code>def put_image_policy(*, body: PutImagePolicyRequest | PutImagePolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PutImagePolicyResponse, PutImagePolicyErrorBody]</code></summary>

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
result = client.putimagepolicy.with_raw_response.put_image_policy(
    body=PutImagePolicyRequest(
        image_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1",
        policy="{\"Version\": \"2012-10-17\", \"Statement\": [{\"Effect\": \"Allow\", \"Principal\": {\"AWS\": \"arn:aws:iam::444455556666:root\"}, \"Action\": [\"imagebuilder:GetImage\", \"imagebuilder:ListImages\"], \"Resource\": [\"arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1\"]}]}",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutImagePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutImagePolicyErrorBody
```

**Async**

```python
result = await async_client.putimagepolicy.with_raw_response.put_image_policy(
    body=PutImagePolicyRequest(
        image_arn="arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1",
        policy="{\"Version\": \"2012-10-17\", \"Statement\": [{\"Effect\": \"Allow\", \"Principal\": {\"AWS\": \"arn:aws:iam::444455556666:root\"}, \"Action\": [\"imagebuilder:GetImage\", \"imagebuilder:ListImages\"], \"Resource\": [\"arn:aws:imagebuilder:us-west-2:111122223333:image/my-example-recipe/1.0.0/1\"]}]}",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutImagePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutImagePolicyErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[PutImagePolicyResponse](amazon_ec2_image_builder/models/put_image_policy_response.py), [PutImagePolicyErrorBody](amazon_ec2_image_builder/errors/put_image_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PutImagePolicyResponse](amazon_ec2_image_builder/models/put_image_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutImagePolicyErrorBody](amazon_ec2_image_builder/errors/put_image_policy_error.py)</code>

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
<summary><code>def put_image_recipe_policy(*, body: PutImageRecipePolicyRequest | PutImageRecipePolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PutImageRecipePolicyResponse, PutImageRecipePolicyErrorBody]</code></summary>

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
result = client.putimagerecipepolicy.with_raw_response.put_image_recipe_policy(
    body=PutImageRecipePolicyRequest(
        image_recipe_arn="arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0",
        policy="{\"Version\": \"2012-10-17\", \"Statement\": [{\"Effect\": \"Allow\", \"Principal\": {\"AWS\": \"arn:aws:iam::444455556666:root\"}, \"Action\": [\"imagebuilder:GetImageRecipe\", \"imagebuilder:ListImageRecipes\"], \"Resource\": \"arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0\"}]}",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutImageRecipePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutImageRecipePolicyErrorBody
```

**Async**

```python
result = await async_client.putimagerecipepolicy.with_raw_response.put_image_recipe_policy(
    body=PutImageRecipePolicyRequest(
        image_recipe_arn="arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0",
        policy="{\"Version\": \"2012-10-17\", \"Statement\": [{\"Effect\": \"Allow\", \"Principal\": {\"AWS\": \"arn:aws:iam::444455556666:root\"}, \"Action\": [\"imagebuilder:GetImageRecipe\", \"imagebuilder:ListImageRecipes\"], \"Resource\": \"arn:aws:imagebuilder:us-west-2:111122223333:image-recipe/my-example-recipe/1.0.0\"}]}",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutImageRecipePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutImageRecipePolicyErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[PutImageRecipePolicyResponse](amazon_ec2_image_builder/models/put_image_recipe_policy_response.py), [PutImageRecipePolicyErrorBody](amazon_ec2_image_builder/errors/put_image_recipe_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PutImageRecipePolicyResponse](amazon_ec2_image_builder/models/put_image_recipe_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutImageRecipePolicyErrorBody](amazon_ec2_image_builder/errors/put_image_recipe_policy_error.py)</code>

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
<summary><code>def start_image_pipeline_execution(*, body: StartImagePipelineExecutionRequest | StartImagePipelineExecutionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartImagePipelineExecutionResponse, StartImagePipelineExecutionErrorBody]</code></summary>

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
result = client.startimagepipelineexecution.with_raw_response.start_image_pipeline_execution(
    body=StartImagePipelineExecutionRequest(
        image_pipeline_arn="arn:aws:imagebuilder:us-west-2:111122223333:image-pipeline/my-example-pipeline",
        client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE66666",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartImagePipelineExecutionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartImagePipelineExecutionErrorBody
```

**Async**

```python
result = await async_client.startimagepipelineexecution.with_raw_response.start_image_pipeline_execution(
    body=StartImagePipelineExecutionRequest(
        image_pipeline_arn="arn:aws:imagebuilder:us-west-2:111122223333:image-pipeline/my-example-pipeline",
        client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLE66666",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartImagePipelineExecutionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartImagePipelineExecutionErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[StartImagePipelineExecutionResponse](amazon_ec2_image_builder/models/start_image_pipeline_execution_response.py), [StartImagePipelineExecutionErrorBody](amazon_ec2_image_builder/errors/start_image_pipeline_execution_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartImagePipelineExecutionResponse](amazon_ec2_image_builder/models/start_image_pipeline_execution_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartImagePipelineExecutionErrorBody](amazon_ec2_image_builder/errors/start_image_pipeline_execution_error.py)</code>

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
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]</code></summary>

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
result = client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[ListTagsForResourceResponse](amazon_ec2_image_builder/models/list_tags_for_resource_response.py), [ListTagsForResourceErrorBody](amazon_ec2_image_builder/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceResponse](amazon_ec2_image_builder/models/list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_ec2_image_builder/errors/list_tags_for_resource_error.py)</code>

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
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceErrorBody]</code></summary>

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
result = client.tags.with_raw_response.tag_resource(
    "some example string", body=TagsRequest(tags={"Environment": "Production", "CostCenter": "12345"})
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource(
    "some example string", body=TagsRequest(tags={"Environment": "Production", "CostCenter": "12345"})
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceErrorBody](amazon_ec2_image_builder/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_ec2_image_builder/errors/tag_resource_error.py)</code>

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
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceErrorBody]</code></summary>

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
result = client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceErrorBody](amazon_ec2_image_builder/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_ec2_image_builder/errors/untag_resource_error.py)</code>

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
<summary><code>def update_distribution_configuration(*, body: UpdateDistributionConfigurationRequest | UpdateDistributionConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateDistributionConfigurationResponse, UpdateDistributionConfigurationErrorBody]</code></summary>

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
result = client.updatedistributionconfiguration.with_raw_response.update_distribution_configuration(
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
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDistributionConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDistributionConfigurationErrorBody
```

**Async**

```python
result = await async_client.updatedistributionconfiguration.with_raw_response.update_distribution_configuration(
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
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDistributionConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDistributionConfigurationErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[UpdateDistributionConfigurationResponse](amazon_ec2_image_builder/models/update_distribution_configuration_response.py), [UpdateDistributionConfigurationErrorBody](amazon_ec2_image_builder/errors/update_distribution_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateDistributionConfigurationResponse](amazon_ec2_image_builder/models/update_distribution_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateDistributionConfigurationErrorBody](amazon_ec2_image_builder/errors/update_distribution_configuration_error.py)</code>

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
<summary><code>def update_image_pipeline(*, body: UpdateImagePipelineRequest | UpdateImagePipelineRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateImagePipelineResponse, UpdateImagePipelineErrorBody]</code></summary>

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
result = client.updateimagepipeline.with_raw_response.update_image_pipeline(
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
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateImagePipelineResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateImagePipelineErrorBody
```

**Async**

```python
result = await async_client.updateimagepipeline.with_raw_response.update_image_pipeline(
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
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateImagePipelineResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateImagePipelineErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[UpdateImagePipelineResponse](amazon_ec2_image_builder/models/update_image_pipeline_response.py), [UpdateImagePipelineErrorBody](amazon_ec2_image_builder/errors/update_image_pipeline_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateImagePipelineResponse](amazon_ec2_image_builder/models/update_image_pipeline_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateImagePipelineErrorBody](amazon_ec2_image_builder/errors/update_image_pipeline_error.py)</code>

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
<summary><code>def update_infrastructure_configuration(*, body: UpdateInfrastructureConfigurationRequest | UpdateInfrastructureConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateInfrastructureConfigurationResponse, UpdateInfrastructureConfigurationErrorBody]</code></summary>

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
result = client.updateinfrastructureconfiguration.with_raw_response.update_infrastructure_configuration(
    body=UpdateInfrastructureConfigurationRequest(
        infrastructure_configuration_arn="arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure",
        description="An infrastructure configuration for Amazon Linux builds",
        instance_types=["t3.large", "t3.xlarge"],
        instance_profile_name="EC2InstanceProfileForImageBuilder",
        terminate_instance_on_failure=False,
        client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLEbbbbb",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateInfrastructureConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateInfrastructureConfigurationErrorBody
```

**Async**

```python
result = await async_client.updateinfrastructureconfiguration.with_raw_response.update_infrastructure_configuration(
    body=UpdateInfrastructureConfigurationRequest(
        infrastructure_configuration_arn="arn:aws:imagebuilder:us-west-2:111122223333:infrastructure-configuration/my-example-infrastructure",
        description="An infrastructure configuration for Amazon Linux builds",
        instance_types=["t3.large", "t3.xlarge"],
        instance_profile_name="EC2InstanceProfileForImageBuilder",
        terminate_instance_on_failure=False,
        client_token="a1b2c3d4-5678-90ab-cdef-EXAMPLEbbbbb",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateInfrastructureConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateInfrastructureConfigurationErrorBody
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

**Returns**: <code>[ApiResult](amazon_ec2_image_builder/core/results.py)&#91;[UpdateInfrastructureConfigurationResponse](amazon_ec2_image_builder/models/update_infrastructure_configuration_response.py), [UpdateInfrastructureConfigurationErrorBody](amazon_ec2_image_builder/errors/update_infrastructure_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateInfrastructureConfigurationResponse](amazon_ec2_image_builder/models/update_infrastructure_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateInfrastructureConfigurationErrorBody](amazon_ec2_image_builder/errors/update_infrastructure_configuration_error.py)</code>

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


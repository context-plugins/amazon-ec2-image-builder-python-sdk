<!-- Generated file — do not edit; regenerated with the SDK. -->

# Createimagepipeline — operations

Accessor: `client.createimagepipeline` · Source: `amazon_ec2_image_builder/apis/createimagepipeline.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.createimagepipeline.create_image_pipeline

- **Route**: `PUT /CreateImagePipeline`
- **Auth**: `sigv4`
- **Signature**: `def create_image_pipeline(*, body: CreateImagePipelineRequest | CreateImagePipelineRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateImagePipelineResponse`
- **Returns (raw)**: `ApiResult[CreateImagePipelineResponse, CreateImagePipelineErrorBody]`
- **Error**: `CreateImagePipelineErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ServiceQuotaExceededException` [402] · `ForbiddenException` [403] · `DryRunOperationException` [412] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateImagePipelineRequest` | `amazon_ec2_image_builder/models/create_image_pipeline_request.py` |
| `CreateImagePipelineRequestDict` | `amazon_ec2_image_builder/models/create_image_pipeline_request.py` |
| `CreateImagePipelineResponse` | `amazon_ec2_image_builder/models/create_image_pipeline_response.py` |
| `CreateImagePipelineErrorBody` | `amazon_ec2_image_builder/errors/create_image_pipeline_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ServiceQuotaExceededException` | `amazon_ec2_image_builder/models/service_quota_exceeded_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `DryRunOperationException` | `amazon_ec2_image_builder/models/dry_run_operation_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |


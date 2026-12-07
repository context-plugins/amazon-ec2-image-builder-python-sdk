<!-- Generated file — do not edit; regenerated with the SDK. -->

# Startimagepipelineexecution — operations

Accessor: `client.startimagepipelineexecution` · Source: `amazon_ec2_image_builder/apis/startimagepipelineexecution.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.startimagepipelineexecution.start_image_pipeline_execution

- **Route**: `PUT /StartImagePipelineExecution`
- **Auth**: `sigv4`
- **Signature**: `def start_image_pipeline_execution(*, body: StartImagePipelineExecutionRequest | StartImagePipelineExecutionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartImagePipelineExecutionResponse`
- **Returns (raw)**: `ApiResult[StartImagePipelineExecutionResponse, StartImagePipelineExecutionErrorBody]`
- **Error**: `StartImagePipelineExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ForbiddenException` [403] · `ResourceNotFoundException` [404] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StartImagePipelineExecutionRequest` | `amazon_ec2_image_builder/models/start_image_pipeline_execution_request.py` |
| `StartImagePipelineExecutionRequestDict` | `amazon_ec2_image_builder/models/start_image_pipeline_execution_request.py` |
| `StartImagePipelineExecutionResponse` | `amazon_ec2_image_builder/models/start_image_pipeline_execution_response.py` |
| `StartImagePipelineExecutionErrorBody` | `amazon_ec2_image_builder/errors/start_image_pipeline_execution_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `ResourceNotFoundException` | `amazon_ec2_image_builder/models/resource_not_found_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |


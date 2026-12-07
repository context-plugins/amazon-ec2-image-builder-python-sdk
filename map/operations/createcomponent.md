<!-- Generated file — do not edit; regenerated with the SDK. -->

# Createcomponent — operations

Accessor: `client.createcomponent` · Source: `amazon_ec2_image_builder/apis/createcomponent.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.createcomponent.create_component

- **Route**: `PUT /CreateComponent`
- **Auth**: `sigv4`
- **Signature**: `def create_component(*, body: CreateComponentRequest | CreateComponentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateComponentResponse`
- **Returns (raw)**: `ApiResult[CreateComponentResponse, CreateComponentErrorBody]`
- **Error**: `CreateComponentErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ServiceQuotaExceededException` [402] · `ForbiddenException` [403] · `DryRunOperationException` [412] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateComponentRequest` | `amazon_ec2_image_builder/models/create_component_request.py` |
| `CreateComponentRequestDict` | `amazon_ec2_image_builder/models/create_component_request.py` |
| `CreateComponentResponse` | `amazon_ec2_image_builder/models/create_component_response.py` |
| `CreateComponentErrorBody` | `amazon_ec2_image_builder/errors/create_component_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ServiceQuotaExceededException` | `amazon_ec2_image_builder/models/service_quota_exceeded_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `DryRunOperationException` | `amazon_ec2_image_builder/models/dry_run_operation_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |


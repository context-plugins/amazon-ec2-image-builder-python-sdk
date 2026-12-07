<!-- Generated file — do not edit; regenerated with the SDK. -->

# Listcomponentbuildversions — operations

Accessor: `client.listcomponentbuildversions` · Source: `amazon_ec2_image_builder/apis/listcomponentbuildversions.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.listcomponentbuildversions.list_component_build_versions

- **Route**: `POST /ListComponentBuildVersions`
- **Auth**: `sigv4`
- **Signature**: `def list_component_build_versions(*, body: ListComponentBuildVersionsRequest | ListComponentBuildVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListComponentBuildVersionsResponse`
- **Returns (raw)**: `ApiResult[ListComponentBuildVersionsResponse, ListComponentBuildVersionsErrorBody]`
- **Error**: `ListComponentBuildVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ForbiddenException` [403] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListComponentBuildVersionsRequest` | `amazon_ec2_image_builder/models/list_component_build_versions_request.py` |
| `ListComponentBuildVersionsRequestDict` | `amazon_ec2_image_builder/models/list_component_build_versions_request.py` |
| `ListComponentBuildVersionsResponse` | `amazon_ec2_image_builder/models/list_component_build_versions_response.py` |
| `ListComponentBuildVersionsErrorBody` | `amazon_ec2_image_builder/errors/list_component_build_versions_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |


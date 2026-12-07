<!-- Generated file — do not edit; regenerated with the SDK. -->

# Listimagebuildversions — operations

Accessor: `client.listimagebuildversions` · Source: `amazon_ec2_image_builder/apis/listimagebuildversions.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.listimagebuildversions.list_image_build_versions

- **Route**: `POST /ListImageBuildVersions`
- **Auth**: `sigv4`
- **Signature**: `def list_image_build_versions(*, body: ListImageBuildVersionsRequest | ListImageBuildVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListImageBuildVersionsResponse`
- **Returns (raw)**: `ApiResult[ListImageBuildVersionsResponse, ListImageBuildVersionsErrorBody]`
- **Error**: `ListImageBuildVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ForbiddenException` [403] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListImageBuildVersionsRequest` | `amazon_ec2_image_builder/models/list_image_build_versions_request.py` |
| `ListImageBuildVersionsRequestDict` | `amazon_ec2_image_builder/models/list_image_build_versions_request.py` |
| `ListImageBuildVersionsResponse` | `amazon_ec2_image_builder/models/list_image_build_versions_response.py` |
| `ListImageBuildVersionsErrorBody` | `amazon_ec2_image_builder/errors/list_image_build_versions_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |


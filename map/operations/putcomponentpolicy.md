<!-- Generated file — do not edit; regenerated with the SDK. -->

# Putcomponentpolicy — operations

Accessor: `client.putcomponentpolicy` · Source: `amazon_ec2_image_builder/apis/putcomponentpolicy.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.putcomponentpolicy.put_component_policy

- **Route**: `PUT /PutComponentPolicy`
- **Auth**: `sigv4`
- **Signature**: `def put_component_policy(*, body: PutComponentPolicyRequest | PutComponentPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `PutComponentPolicyResponse`
- **Returns (raw)**: `ApiResult[PutComponentPolicyResponse, PutComponentPolicyErrorBody]`
- **Error**: `PutComponentPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ForbiddenException` [403] · `ResourceNotFoundException` [404] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PutComponentPolicyRequest` | `amazon_ec2_image_builder/models/put_component_policy_request.py` |
| `PutComponentPolicyRequestDict` | `amazon_ec2_image_builder/models/put_component_policy_request.py` |
| `PutComponentPolicyResponse` | `amazon_ec2_image_builder/models/put_component_policy_response.py` |
| `PutComponentPolicyErrorBody` | `amazon_ec2_image_builder/errors/put_component_policy_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `ResourceNotFoundException` | `amazon_ec2_image_builder/models/resource_not_found_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |


<!-- Generated file — do not edit; regenerated with the SDK. -->

# Getimagerecipepolicy — operations

Accessor: `client.getimagerecipepolicy` · Source: `amazon_ec2_image_builder/apis/getimagerecipepolicy.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.getimagerecipepolicy.get_image_recipe_policy

- **Route**: `GET /GetImageRecipePolicy`
- **Auth**: `sigv4`
- **Signature**: `def get_image_recipe_policy(image_recipe_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `image_recipe_arn`
- **Params**: `image_recipe_arn` — query `imageRecipeArn`
- **Returns (parsed)**: `GetImageRecipePolicyResponse`
- **Returns (raw)**: `ApiResult[GetImageRecipePolicyResponse, GetImageRecipePolicyErrorBody]`
- **Error**: `GetImageRecipePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ForbiddenException` [403] · `ResourceNotFoundException` [404] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetImageRecipePolicyResponse` | `amazon_ec2_image_builder/models/get_image_recipe_policy_response.py` |
| `GetImageRecipePolicyErrorBody` | `amazon_ec2_image_builder/errors/get_image_recipe_policy_error.py` |
| `InvalidRequestException` | `amazon_ec2_image_builder/models/invalid_request_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `ResourceNotFoundException` | `amazon_ec2_image_builder/models/resource_not_found_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |


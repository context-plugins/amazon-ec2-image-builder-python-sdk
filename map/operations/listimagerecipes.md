<!-- Generated file — do not edit; regenerated with the SDK. -->

# Listimagerecipes — operations

Accessor: `client.listimagerecipes` · Source: `amazon_ec2_image_builder/apis/listimagerecipes.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.listimagerecipes.list_image_recipes

- **Route**: `POST /ListImageRecipes`
- **Auth**: `sigv4`
- **Signature**: `def list_image_recipes(*, body: ListImageRecipesRequest | ListImageRecipesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListImageRecipesResponse`
- **Returns (raw)**: `ApiResult[ListImageRecipesResponse, ListImageRecipesErrorBody]`
- **Error**: `ListImageRecipesErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ForbiddenException` [403] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListImageRecipesRequest` | `amazon_ec2_image_builder/models/list_image_recipes_request.py` |
| `ListImageRecipesRequestDict` | `amazon_ec2_image_builder/models/list_image_recipes_request.py` |
| `ListImageRecipesResponse` | `amazon_ec2_image_builder/models/list_image_recipes_response.py` |
| `ListImageRecipesErrorBody` | `amazon_ec2_image_builder/errors/list_image_recipes_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |


<!-- Generated file — do not edit; regenerated with the SDK. -->

# Getimage — operations

Accessor: `client.getimage` · Source: `amazon_ec2_image_builder/apis/getimage.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.getimage.get_image

- **Route**: `GET /GetImage`
- **Auth**: `sigv4`
- **Signature**: `def get_image(image_build_version_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `image_build_version_arn`
- **Params**: `image_build_version_arn` — query `imageBuildVersionArn`
- **Returns (parsed)**: `GetImageResponse`
- **Returns (raw)**: `ApiResult[GetImageResponse, GetImageErrorBody]`
- **Error**: `GetImageErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ForbiddenException` [403] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetImageResponse` | `amazon_ec2_image_builder/models/get_image_response.py` |
| `GetImageErrorBody` | `amazon_ec2_image_builder/errors/get_image_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |


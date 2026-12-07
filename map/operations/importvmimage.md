<!-- Generated file — do not edit; regenerated with the SDK. -->

# Importvmimage — operations

Accessor: `client.importvmimage` · Source: `amazon_ec2_image_builder/apis/importvmimage.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.importvmimage.import_vm_image

- **Route**: `PUT /ImportVmImage`
- **Auth**: `sigv4`
- **Signature**: `def import_vm_image(*, body: ImportVmImageRequest | ImportVmImageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ImportVmImageResponse`
- **Returns (raw)**: `ApiResult[ImportVmImageResponse, ImportVmImageErrorBody]`
- **Error**: `ImportVmImageErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ImportVmImageRequest` | `amazon_ec2_image_builder/models/import_vm_image_request.py` |
| `ImportVmImageRequestDict` | `amazon_ec2_image_builder/models/import_vm_image_request.py` |
| `ImportVmImageResponse` | `amazon_ec2_image_builder/models/import_vm_image_response.py` |
| `ImportVmImageErrorBody` | `amazon_ec2_image_builder/errors/import_vm_image_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |


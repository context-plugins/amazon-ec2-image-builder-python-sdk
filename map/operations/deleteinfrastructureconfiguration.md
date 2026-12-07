<!-- Generated file — do not edit; regenerated with the SDK. -->

# Deleteinfrastructureconfiguration — operations

Accessor: `client.deleteinfrastructureconfiguration` · Source: `amazon_ec2_image_builder/apis/deleteinfrastructureconfiguration.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.deleteinfrastructureconfiguration.delete_infrastructure_configuration

- **Route**: `DELETE /DeleteInfrastructureConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def delete_infrastructure_configuration(infrastructure_configuration_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `infrastructure_configuration_arn`
- **Params**: `infrastructure_configuration_arn` — query `infrastructureConfigurationArn`
- **Returns (parsed)**: `DeleteInfrastructureConfigurationResponse`
- **Returns (raw)**: `ApiResult[DeleteInfrastructureConfigurationResponse, DeleteInfrastructureConfigurationErrorBody]`
- **Error**: `DeleteInfrastructureConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ForbiddenException` [403] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteInfrastructureConfigurationResponse` | `amazon_ec2_image_builder/models/delete_infrastructure_configuration_response.py` |
| `DeleteInfrastructureConfigurationErrorBody` | `amazon_ec2_image_builder/errors/delete_infrastructure_configuration_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |


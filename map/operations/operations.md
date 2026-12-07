<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_ec2_image_builder/apis/operations.py` · 21 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.cancel_lifecycle_execution

- **Route**: `PUT /CancelLifecycleExecution`
- **Auth**: `sigv4`
- **Signature**: `def cancel_lifecycle_execution(*, body: CancelLifecycleExecutionRequest | CancelLifecycleExecutionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CancelLifecycleExecutionResponse`
- **Returns (raw)**: `ApiResult[CancelLifecycleExecutionResponse, CancelLifecycleExecutionErrorBody]`
- **Error**: `CancelLifecycleExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ForbiddenException` [403] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CancelLifecycleExecutionRequest` | `amazon_ec2_image_builder/models/cancel_lifecycle_execution_request.py` |
| `CancelLifecycleExecutionRequestDict` | `amazon_ec2_image_builder/models/cancel_lifecycle_execution_request.py` |
| `CancelLifecycleExecutionResponse` | `amazon_ec2_image_builder/models/cancel_lifecycle_execution_response.py` |
| `CancelLifecycleExecutionErrorBody` | `amazon_ec2_image_builder/errors/cancel_lifecycle_execution_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |

### client.operations.create_lifecycle_policy

- **Route**: `PUT /CreateLifecyclePolicy`
- **Auth**: `sigv4`
- **Signature**: `def create_lifecycle_policy(*, body: CreateLifecyclePolicyRequest | CreateLifecyclePolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateLifecyclePolicyResponse`
- **Returns (raw)**: `ApiResult[CreateLifecyclePolicyResponse, CreateLifecyclePolicyErrorBody]`
- **Error**: `CreateLifecyclePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ServiceQuotaExceededException` [402] · `ForbiddenException` [403] · `DryRunOperationException` [412] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateLifecyclePolicyRequest` | `amazon_ec2_image_builder/models/create_lifecycle_policy_request.py` |
| `CreateLifecyclePolicyRequestDict` | `amazon_ec2_image_builder/models/create_lifecycle_policy_request.py` |
| `CreateLifecyclePolicyResponse` | `amazon_ec2_image_builder/models/create_lifecycle_policy_response.py` |
| `CreateLifecyclePolicyErrorBody` | `amazon_ec2_image_builder/errors/create_lifecycle_policy_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ServiceQuotaExceededException` | `amazon_ec2_image_builder/models/service_quota_exceeded_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `DryRunOperationException` | `amazon_ec2_image_builder/models/dry_run_operation_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |

### client.operations.create_workflow

- **Route**: `PUT /CreateWorkflow`
- **Auth**: `sigv4`
- **Signature**: `def create_workflow(*, body: CreateWorkflowRequest | CreateWorkflowRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateWorkflowResponse`
- **Returns (raw)**: `ApiResult[CreateWorkflowResponse, CreateWorkflowErrorBody]`
- **Error**: `CreateWorkflowErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ServiceQuotaExceededException` [402] · `ForbiddenException` [403] · `DryRunOperationException` [412] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateWorkflowRequest` | `amazon_ec2_image_builder/models/create_workflow_request.py` |
| `CreateWorkflowRequestDict` | `amazon_ec2_image_builder/models/create_workflow_request.py` |
| `CreateWorkflowResponse` | `amazon_ec2_image_builder/models/create_workflow_response.py` |
| `CreateWorkflowErrorBody` | `amazon_ec2_image_builder/errors/create_workflow_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ServiceQuotaExceededException` | `amazon_ec2_image_builder/models/service_quota_exceeded_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `DryRunOperationException` | `amazon_ec2_image_builder/models/dry_run_operation_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |

### client.operations.delete_lifecycle_policy

- **Route**: `DELETE /DeleteLifecyclePolicy`
- **Auth**: `sigv4`
- **Signature**: `def delete_lifecycle_policy(lifecycle_policy_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `lifecycle_policy_arn`
- **Params**: `lifecycle_policy_arn` — query `lifecyclePolicyArn`
- **Returns (parsed)**: `DeleteLifecyclePolicyResponse`
- **Returns (raw)**: `ApiResult[DeleteLifecyclePolicyResponse, DeleteLifecyclePolicyErrorBody]`
- **Error**: `DeleteLifecyclePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ForbiddenException` [403] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteLifecyclePolicyResponse` | `amazon_ec2_image_builder/models/delete_lifecycle_policy_response.py` |
| `DeleteLifecyclePolicyErrorBody` | `amazon_ec2_image_builder/errors/delete_lifecycle_policy_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |

### client.operations.delete_workflow

- **Route**: `DELETE /DeleteWorkflow`
- **Auth**: `sigv4`
- **Signature**: `def delete_workflow(workflow_build_version_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_build_version_arn`
- **Params**: `workflow_build_version_arn` — query `workflowBuildVersionArn`
- **Returns (parsed)**: `DeleteWorkflowResponse`
- **Returns (raw)**: `ApiResult[DeleteWorkflowResponse, DeleteWorkflowErrorBody]`
- **Error**: `DeleteWorkflowErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ForbiddenException` [403] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteWorkflowResponse` | `amazon_ec2_image_builder/models/delete_workflow_response.py` |
| `DeleteWorkflowErrorBody` | `amazon_ec2_image_builder/errors/delete_workflow_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |

### client.operations.distribute_image

- **Route**: `PUT /DistributeImage`
- **Auth**: `sigv4`
- **Signature**: `def distribute_image(*, body: DistributeImageRequest | DistributeImageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DistributeImageResponse`
- **Returns (raw)**: `ApiResult[DistributeImageResponse, DistributeImageErrorBody]`
- **Error**: `DistributeImageErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DistributeImageRequest` | `amazon_ec2_image_builder/models/distribute_image_request.py` |
| `DistributeImageRequestDict` | `amazon_ec2_image_builder/models/distribute_image_request.py` |
| `DistributeImageResponse` | `amazon_ec2_image_builder/models/distribute_image_response.py` |
| `DistributeImageErrorBody` | `amazon_ec2_image_builder/errors/distribute_image_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ServiceQuotaExceededException` | `amazon_ec2_image_builder/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_ec2_image_builder/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_ec2_image_builder/models/resource_not_found_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |

### client.operations.get_lifecycle_execution

- **Route**: `GET /GetLifecycleExecution`
- **Auth**: `sigv4`
- **Signature**: `def get_lifecycle_execution(lifecycle_execution_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `lifecycle_execution_id`
- **Params**: `lifecycle_execution_id` — query `lifecycleExecutionId`
- **Returns (parsed)**: `GetLifecycleExecutionResponse`
- **Returns (raw)**: `ApiResult[GetLifecycleExecutionResponse, GetLifecycleExecutionErrorBody]`
- **Error**: `GetLifecycleExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ForbiddenException` [403] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetLifecycleExecutionResponse` | `amazon_ec2_image_builder/models/get_lifecycle_execution_response.py` |
| `GetLifecycleExecutionErrorBody` | `amazon_ec2_image_builder/errors/get_lifecycle_execution_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |

### client.operations.get_lifecycle_policy

- **Route**: `GET /GetLifecyclePolicy`
- **Auth**: `sigv4`
- **Signature**: `def get_lifecycle_policy(lifecycle_policy_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `lifecycle_policy_arn`
- **Params**: `lifecycle_policy_arn` — query `lifecyclePolicyArn`
- **Returns (parsed)**: `GetLifecyclePolicyResponse`
- **Returns (raw)**: `ApiResult[GetLifecyclePolicyResponse, GetLifecyclePolicyErrorBody]`
- **Error**: `GetLifecyclePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ForbiddenException` [403] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetLifecyclePolicyResponse` | `amazon_ec2_image_builder/models/get_lifecycle_policy_response.py` |
| `GetLifecyclePolicyErrorBody` | `amazon_ec2_image_builder/errors/get_lifecycle_policy_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |

### client.operations.get_marketplace_resource

- **Route**: `POST /GetMarketplaceResource`
- **Auth**: `sigv4`
- **Signature**: `def get_marketplace_resource(*, body: GetMarketplaceResourceRequest | GetMarketplaceResourceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetMarketplaceResourceResponse`
- **Returns (raw)**: `ApiResult[GetMarketplaceResourceResponse, GetMarketplaceResourceErrorBody]`
- **Error**: `GetMarketplaceResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ForbiddenException` [403] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMarketplaceResourceRequest` | `amazon_ec2_image_builder/models/get_marketplace_resource_request.py` |
| `GetMarketplaceResourceRequestDict` | `amazon_ec2_image_builder/models/get_marketplace_resource_request.py` |
| `GetMarketplaceResourceResponse` | `amazon_ec2_image_builder/models/get_marketplace_resource_response.py` |
| `GetMarketplaceResourceErrorBody` | `amazon_ec2_image_builder/errors/get_marketplace_resource_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |

### client.operations.get_workflow

- **Route**: `GET /GetWorkflow`
- **Auth**: `sigv4`
- **Signature**: `def get_workflow(workflow_build_version_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_build_version_arn`
- **Params**: `workflow_build_version_arn` — query `workflowBuildVersionArn`
- **Returns (parsed)**: `GetWorkflowResponse`
- **Returns (raw)**: `ApiResult[GetWorkflowResponse, GetWorkflowErrorBody]`
- **Error**: `GetWorkflowErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ForbiddenException` [403] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetWorkflowResponse` | `amazon_ec2_image_builder/models/get_workflow_response.py` |
| `GetWorkflowErrorBody` | `amazon_ec2_image_builder/errors/get_workflow_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |

### client.operations.import_disk_image

- **Route**: `PUT /ImportDiskImage`
- **Auth**: `sigv4`
- **Signature**: `def import_disk_image(*, body: ImportDiskImageRequest | ImportDiskImageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ImportDiskImageResponse`
- **Returns (raw)**: `ApiResult[ImportDiskImageResponse, ImportDiskImageErrorBody]`
- **Error**: `ImportDiskImageErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `AccessDeniedException` [403] · `TooManyRequestsException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ImportDiskImageRequest` | `amazon_ec2_image_builder/models/import_disk_image_request.py` |
| `ImportDiskImageRequestDict` | `amazon_ec2_image_builder/models/import_disk_image_request.py` |
| `ImportDiskImageResponse` | `amazon_ec2_image_builder/models/import_disk_image_response.py` |
| `ImportDiskImageErrorBody` | `amazon_ec2_image_builder/errors/import_disk_image_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `AccessDeniedException` | `amazon_ec2_image_builder/models/access_denied_exception.py` |
| `TooManyRequestsException` | `amazon_ec2_image_builder/models/too_many_requests_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |

### client.operations.list_lifecycle_execution_resources

- **Route**: `POST /ListLifecycleExecutionResources`
- **Auth**: `sigv4`
- **Signature**: `def list_lifecycle_execution_resources(*, body: ListLifecycleExecutionResourcesRequest | ListLifecycleExecutionResourcesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListLifecycleExecutionResourcesResponse`
- **Returns (raw)**: `ApiResult[ListLifecycleExecutionResourcesResponse, ListLifecycleExecutionResourcesErrorBody]`
- **Error**: `ListLifecycleExecutionResourcesErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ForbiddenException` [403] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListLifecycleExecutionResourcesRequest` | `amazon_ec2_image_builder/models/list_lifecycle_execution_resources_request.py` |
| `ListLifecycleExecutionResourcesRequestDict` | `amazon_ec2_image_builder/models/list_lifecycle_execution_resources_request.py` |
| `ListLifecycleExecutionResourcesResponse` | `amazon_ec2_image_builder/models/list_lifecycle_execution_resources_response.py` |
| `ListLifecycleExecutionResourcesErrorBody` | `amazon_ec2_image_builder/errors/list_lifecycle_execution_resources_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |

### client.operations.list_lifecycle_executions

- **Route**: `POST /ListLifecycleExecutions`
- **Auth**: `sigv4`
- **Signature**: `def list_lifecycle_executions(*, body: ListLifecycleExecutionsRequest | ListLifecycleExecutionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListLifecycleExecutionsResponse`
- **Returns (raw)**: `ApiResult[ListLifecycleExecutionsResponse, ListLifecycleExecutionsErrorBody]`
- **Error**: `ListLifecycleExecutionsErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ForbiddenException` [403] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListLifecycleExecutionsRequest` | `amazon_ec2_image_builder/models/list_lifecycle_executions_request.py` |
| `ListLifecycleExecutionsRequestDict` | `amazon_ec2_image_builder/models/list_lifecycle_executions_request.py` |
| `ListLifecycleExecutionsResponse` | `amazon_ec2_image_builder/models/list_lifecycle_executions_response.py` |
| `ListLifecycleExecutionsErrorBody` | `amazon_ec2_image_builder/errors/list_lifecycle_executions_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |

### client.operations.list_lifecycle_policies

- **Route**: `POST /ListLifecyclePolicies`
- **Auth**: `sigv4`
- **Signature**: `def list_lifecycle_policies(*, body: ListLifecyclePoliciesRequest | ListLifecyclePoliciesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListLifecyclePoliciesResponse`
- **Returns (raw)**: `ApiResult[ListLifecyclePoliciesResponse, ListLifecyclePoliciesErrorBody]`
- **Error**: `ListLifecyclePoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ForbiddenException` [403] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListLifecyclePoliciesRequest` | `amazon_ec2_image_builder/models/list_lifecycle_policies_request.py` |
| `ListLifecyclePoliciesRequestDict` | `amazon_ec2_image_builder/models/list_lifecycle_policies_request.py` |
| `ListLifecyclePoliciesResponse` | `amazon_ec2_image_builder/models/list_lifecycle_policies_response.py` |
| `ListLifecyclePoliciesErrorBody` | `amazon_ec2_image_builder/errors/list_lifecycle_policies_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |

### client.operations.list_waiting_workflow_steps

- **Route**: `POST /ListWaitingWorkflowSteps`
- **Auth**: `sigv4`
- **Signature**: `def list_waiting_workflow_steps(*, body: ListWaitingWorkflowStepsRequest | ListWaitingWorkflowStepsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListWaitingWorkflowStepsResponse`
- **Returns (raw)**: `ApiResult[ListWaitingWorkflowStepsResponse, ListWaitingWorkflowStepsErrorBody]`
- **Error**: `ListWaitingWorkflowStepsErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ForbiddenException` [403] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListWaitingWorkflowStepsRequest` | `amazon_ec2_image_builder/models/list_waiting_workflow_steps_request.py` |
| `ListWaitingWorkflowStepsRequestDict` | `amazon_ec2_image_builder/models/list_waiting_workflow_steps_request.py` |
| `ListWaitingWorkflowStepsResponse` | `amazon_ec2_image_builder/models/list_waiting_workflow_steps_response.py` |
| `ListWaitingWorkflowStepsErrorBody` | `amazon_ec2_image_builder/errors/list_waiting_workflow_steps_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |

### client.operations.list_workflow_build_versions

- **Route**: `POST /ListWorkflowBuildVersions`
- **Auth**: `sigv4`
- **Signature**: `def list_workflow_build_versions(*, body: ListWorkflowBuildVersionsRequest | ListWorkflowBuildVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListWorkflowBuildVersionsResponse`
- **Returns (raw)**: `ApiResult[ListWorkflowBuildVersionsResponse, ListWorkflowBuildVersionsErrorBody]`
- **Error**: `ListWorkflowBuildVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ForbiddenException` [403] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListWorkflowBuildVersionsRequest` | `amazon_ec2_image_builder/models/list_workflow_build_versions_request.py` |
| `ListWorkflowBuildVersionsRequestDict` | `amazon_ec2_image_builder/models/list_workflow_build_versions_request.py` |
| `ListWorkflowBuildVersionsResponse` | `amazon_ec2_image_builder/models/list_workflow_build_versions_response.py` |
| `ListWorkflowBuildVersionsErrorBody` | `amazon_ec2_image_builder/errors/list_workflow_build_versions_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |

### client.operations.list_workflows

- **Route**: `POST /ListWorkflows`
- **Auth**: `sigv4`
- **Signature**: `def list_workflows(*, body: ListWorkflowsRequest | ListWorkflowsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListWorkflowsResponse`
- **Returns (raw)**: `ApiResult[ListWorkflowsResponse, ListWorkflowsErrorBody]`
- **Error**: `ListWorkflowsErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ForbiddenException` [403] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListWorkflowsRequest` | `amazon_ec2_image_builder/models/list_workflows_request.py` |
| `ListWorkflowsRequestDict` | `amazon_ec2_image_builder/models/list_workflows_request.py` |
| `ListWorkflowsResponse` | `amazon_ec2_image_builder/models/list_workflows_response.py` |
| `ListWorkflowsErrorBody` | `amazon_ec2_image_builder/errors/list_workflows_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |

### client.operations.retry_image

- **Route**: `PUT /RetryImage`
- **Auth**: `sigv4`
- **Signature**: `def retry_image(*, body: RetryImageRequest | RetryImageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `RetryImageResponse`
- **Returns (raw)**: `ApiResult[RetryImageResponse, RetryImageErrorBody]`
- **Error**: `RetryImageErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ForbiddenException` [403] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RetryImageRequest` | `amazon_ec2_image_builder/models/retry_image_request.py` |
| `RetryImageRequestDict` | `amazon_ec2_image_builder/models/retry_image_request.py` |
| `RetryImageResponse` | `amazon_ec2_image_builder/models/retry_image_response.py` |
| `RetryImageErrorBody` | `amazon_ec2_image_builder/errors/retry_image_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |

### client.operations.send_workflow_step_action

- **Route**: `PUT /SendWorkflowStepAction`
- **Auth**: `sigv4`
- **Signature**: `def send_workflow_step_action(*, body: SendWorkflowStepActionRequest | SendWorkflowStepActionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SendWorkflowStepActionResponse`
- **Returns (raw)**: `ApiResult[SendWorkflowStepActionResponse, SendWorkflowStepActionErrorBody]`
- **Error**: `SendWorkflowStepActionErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ForbiddenException` [403] · `ResourceNotFoundException` [404] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SendWorkflowStepActionRequest` | `amazon_ec2_image_builder/models/send_workflow_step_action_request.py` |
| `SendWorkflowStepActionRequestDict` | `amazon_ec2_image_builder/models/send_workflow_step_action_request.py` |
| `SendWorkflowStepActionResponse` | `amazon_ec2_image_builder/models/send_workflow_step_action_response.py` |
| `SendWorkflowStepActionErrorBody` | `amazon_ec2_image_builder/errors/send_workflow_step_action_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `ResourceNotFoundException` | `amazon_ec2_image_builder/models/resource_not_found_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |

### client.operations.start_resource_state_update

- **Route**: `PUT /StartResourceStateUpdate`
- **Auth**: `sigv4`
- **Signature**: `def start_resource_state_update(*, body: StartResourceStateUpdateRequest | StartResourceStateUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartResourceStateUpdateResponse`
- **Returns (raw)**: `ApiResult[StartResourceStateUpdateResponse, StartResourceStateUpdateErrorBody]`
- **Error**: `StartResourceStateUpdateErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ForbiddenException` [403] · `ResourceNotFoundException` [404] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StartResourceStateUpdateRequest` | `amazon_ec2_image_builder/models/start_resource_state_update_request.py` |
| `StartResourceStateUpdateRequestDict` | `amazon_ec2_image_builder/models/start_resource_state_update_request.py` |
| `StartResourceStateUpdateResponse` | `amazon_ec2_image_builder/models/start_resource_state_update_response.py` |
| `StartResourceStateUpdateErrorBody` | `amazon_ec2_image_builder/errors/start_resource_state_update_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `ResourceNotFoundException` | `amazon_ec2_image_builder/models/resource_not_found_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |

### client.operations.update_lifecycle_policy

- **Route**: `PUT /UpdateLifecyclePolicy`
- **Auth**: `sigv4`
- **Signature**: `def update_lifecycle_policy(*, body: UpdateLifecyclePolicyRequest | UpdateLifecyclePolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateLifecyclePolicyResponse`
- **Returns (raw)**: `ApiResult[UpdateLifecyclePolicyResponse, UpdateLifecyclePolicyErrorBody]`
- **Error**: `UpdateLifecyclePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ForbiddenException` [403] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateLifecyclePolicyRequest` | `amazon_ec2_image_builder/models/update_lifecycle_policy_request.py` |
| `UpdateLifecyclePolicyRequestDict` | `amazon_ec2_image_builder/models/update_lifecycle_policy_request.py` |
| `UpdateLifecyclePolicyResponse` | `amazon_ec2_image_builder/models/update_lifecycle_policy_response.py` |
| `UpdateLifecyclePolicyErrorBody` | `amazon_ec2_image_builder/errors/update_lifecycle_policy_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |


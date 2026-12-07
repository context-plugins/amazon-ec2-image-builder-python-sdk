<!-- Generated file — do not edit; regenerated with the SDK. -->

# Getworkflowexecution — operations

Accessor: `client.getworkflowexecution` · Source: `amazon_ec2_image_builder/apis/getworkflowexecution.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.getworkflowexecution.get_workflow_execution

- **Route**: `GET /GetWorkflowExecution`
- **Auth**: `sigv4`
- **Signature**: `def get_workflow_execution(workflow_execution_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_execution_id`
- **Params**: `workflow_execution_id` — query `workflowExecutionId`
- **Returns (parsed)**: `GetWorkflowExecutionResponse`
- **Returns (raw)**: `ApiResult[GetWorkflowExecutionResponse, GetWorkflowExecutionErrorBody]`
- **Error**: `GetWorkflowExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `ClientException` [400] · `ForbiddenException` [403] · `CallRateLimitExceededException` [429] · `ServiceException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetWorkflowExecutionResponse` | `amazon_ec2_image_builder/models/get_workflow_execution_response.py` |
| `GetWorkflowExecutionErrorBody` | `amazon_ec2_image_builder/errors/get_workflow_execution_error.py` |
| `ClientException` | `amazon_ec2_image_builder/models/client_exception.py` |
| `ForbiddenException` | `amazon_ec2_image_builder/models/forbidden_exception.py` |
| `CallRateLimitExceededException` | `amazon_ec2_image_builder/models/call_rate_limit_exceeded_exception.py` |
| `ServiceException` | `amazon_ec2_image_builder/models/service_exception.py` |
| `ServiceUnavailableException` | `amazon_ec2_image_builder/models/service_unavailable_exception.py` |


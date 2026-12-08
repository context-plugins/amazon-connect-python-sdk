<!-- Generated file — do not edit; regenerated with the SDK. -->

# Notifications — operations

Accessor: `client.notifications` · Source: `amazon_connect/apis/notifications.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.notifications.create_notification

- **Route**: `PUT /notifications/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_notification(instance_id: str, *, body: NotificationsRequest | NotificationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `CreateNotificationResponse`
- **Returns (raw)**: `ApiResult[CreateNotificationResponse, CreateNotificationErrorBody]`
- **Error**: `CreateNotificationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NotificationsRequest` | `amazon_connect/models/notifications_request.py` |
| `NotificationsRequestDict` | `amazon_connect/models/notifications_request.py` |
| `CreateNotificationResponse` | `amazon_connect/models/create_notification_response.py` |
| `CreateNotificationErrorBody` | `amazon_connect/errors/create_notification_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.notifications.delete_notification

- **Route**: `DELETE /notifications/{InstanceId}/{NotificationId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_notification(instance_id: str, notification_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `notification_id`
- **Params**: `instance_id` — path `InstanceId` · `notification_id` — path `NotificationId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteNotificationErrorBody]`
- **Error**: `DeleteNotificationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteNotificationErrorBody` | `amazon_connect/errors/delete_notification_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.notifications.describe_notification

- **Route**: `GET /notifications/{InstanceId}/{NotificationId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_notification(instance_id: str, notification_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `notification_id`
- **Params**: `instance_id` — path `InstanceId` · `notification_id` — path `NotificationId`
- **Returns (parsed)**: `DescribeNotificationResponse`
- **Returns (raw)**: `ApiResult[DescribeNotificationResponse, DescribeNotificationErrorBody]`
- **Error**: `DescribeNotificationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeNotificationResponse` | `amazon_connect/models/describe_notification_response.py` |
| `DescribeNotificationErrorBody` | `amazon_connect/errors/describe_notification_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.notifications.list_notifications

- **Route**: `GET /notifications/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_notifications(instance_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListNotificationsResponse`
- **Returns (raw)**: `ApiResult[ListNotificationsResponse, ListNotificationsErrorBody]`
- **Error**: `ListNotificationsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListNotificationsResponse` | `amazon_connect/models/list_notifications_response.py` |
| `ListNotificationsErrorBody` | `amazon_connect/errors/list_notifications_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.notifications.list_user_notifications

- **Route**: `GET /users/{InstanceId}/{UserId}/notifications`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_user_notifications(instance_id: str, user_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `user_id`
- **Params**: `instance_id` — path `InstanceId` · `user_id` — path `UserId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListUserNotificationsResponse`
- **Returns (raw)**: `ApiResult[ListUserNotificationsResponse, ListUserNotificationsErrorBody]`
- **Error**: `ListUserNotificationsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListUserNotificationsResponse` | `amazon_connect/models/list_user_notifications_response.py` |
| `ListUserNotificationsErrorBody` | `amazon_connect/errors/list_user_notifications_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.notifications.update_notification_content

- **Route**: `POST /notifications/{InstanceId}/{NotificationId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_notification_content(instance_id: str, notification_id: str, *, body: NotificationsRequestUpdateNotificationContent | NotificationsRequestUpdateNotificationContentDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `notification_id`
- **Params**: `instance_id` — path `InstanceId` · `notification_id` — path `NotificationId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateNotificationContentErrorBody]`
- **Error**: `UpdateNotificationContentErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NotificationsRequestUpdateNotificationContent` | `amazon_connect/models/notifications_request_update_notification_content.py` |
| `NotificationsRequestUpdateNotificationContentDict` | `amazon_connect/models/notifications_request_update_notification_content.py` |
| `UpdateNotificationContentErrorBody` | `amazon_connect/errors/update_notification_content_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.notifications.update_user_notification_status

- **Route**: `POST /users/{InstanceId}/{UserId}/notifications/{NotificationId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_user_notification_status(instance_id: str, notification_id: str, user_id: str, *, x_amz_last_modified_time: RFC3339DateTime | None = None, x_amz_last_modified_region: str | None = None, body: UsersNotificationsNotificationIdRequest | UsersNotificationsNotificationIdRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `notification_id`, `user_id`
- **Params**: `instance_id` — path `InstanceId` · `notification_id` — path `NotificationId` · `user_id` — path `UserId` · `x_amz_last_modified_time` — header `x-amz-last-modified-time` · `x_amz_last_modified_region` — header `x-amz-last-modified-region` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateUserNotificationStatusErrorBody]`
- **Error**: `UpdateUserNotificationStatusErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsersNotificationsNotificationIdRequest` | `amazon_connect/models/users_notifications_notification_id_request.py` |
| `UsersNotificationsNotificationIdRequestDict` | `amazon_connect/models/users_notifications_notification_id_request.py` |
| `UpdateUserNotificationStatusErrorBody` | `amazon_connect/errors/update_user_notification_status_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |


from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    RFC3339DateTime,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_notification_error import CreateNotificationErrorBody, create_notification_error_mapper
from ..errors.delete_notification_error import DeleteNotificationErrorBody, delete_notification_error_mapper
from ..errors.describe_notification_error import DescribeNotificationErrorBody, describe_notification_error_mapper
from ..errors.list_notifications_error import ListNotificationsErrorBody, list_notifications_error_mapper
from ..errors.list_user_notifications_error import ListUserNotificationsErrorBody, list_user_notifications_error_mapper
from ..errors.update_notification_content_error import (
    UpdateNotificationContentErrorBody,
    update_notification_content_error_mapper,
)
from ..errors.update_user_notification_status_error import (
    UpdateUserNotificationStatusErrorBody,
    update_user_notification_status_error_mapper,
)
from ..models.create_notification_response import CreateNotificationResponse
from ..models.describe_notification_response import DescribeNotificationResponse
from ..models.list_notifications_response import ListNotificationsResponse
from ..models.list_user_notifications_response import ListUserNotificationsResponse
from ..models.notifications_request import NotificationsRequest, NotificationsRequestDict
from ..models.notifications_request_update_notification_content import (
    NotificationsRequestUpdateNotificationContent,
    NotificationsRequestUpdateNotificationContentDict,
)
from ..models.users_notifications_notification_id_request import (
    UsersNotificationsNotificationIdRequest,
    UsersNotificationsNotificationIdRequestDict,
)
from ..server.server import Server


class Notifications:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = NotificationsWithRawResponse(client, server, auth)

    def create_notification(
        self,
        instance_id: str,
        *,
        body: NotificationsRequest | NotificationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateNotificationResponse:
        """Creates a new notification to be delivered to specified recipients. Notifications can include localized
        content with links, and an optional expiration time. Recipients can be specified as individual user ARNs or
        instance ARNs to target all users in an instance.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException InternalServiceException
                InvalidParameterException; InvalidRequestException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException |
                DuplicateResourceException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.create_notification(instance_id, body=body, request_options=request_options)
        )

    def delete_notification(
        self, instance_id: str, notification_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a notification. Once deleted, the notification is no longer visible to all users and cannot be
        managed through the Admin Website or APIs.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            notification_id: The unique identifier for the notification to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_notification(instance_id, notification_id, request_options=request_options)
        )

    def describe_notification(
        self, instance_id: str, notification_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeNotificationResponse:
        """Retrieves detailed information about a specific notification, including its content, priority, recipients,
        and metadata.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            notification_id: The unique identifier for the notification.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.describe_notification(instance_id, notification_id, request_options=request_options)
        )

    def list_notifications(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListNotificationsResponse:
        """Retrieves a paginated list of all notifications in the Amazon Connect instance.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            next_token: The token for the next set of results. Use the value returned in the previous response to
                retrieve the next page of results.
            max_results: The maximum number of results to return per page. Valid range is 1-100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_notifications(
                instance_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_user_notifications(
        self,
        instance_id: str,
        user_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListUserNotificationsResponse:
        """Retrieves a paginated list of notifications for a specific user, including the notification status for that
        user.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            user_id: The identifier of the user.
            next_token: The token for the next set of results. Use the value returned in the previous response to
                retrieve the next page of results.
            max_results: The maximum number of results to return per page. Valid range is 1-1000.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_user_notifications(
                instance_id, user_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_notification_content(
        self,
        instance_id: str,
        notification_id: str,
        *,
        body: (
            NotificationsRequestUpdateNotificationContent | NotificationsRequestUpdateNotificationContentDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the localized content of an existing notification. This operation applies to all users for whom the
        notification was sent.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            notification_id: The unique identifier for the notification to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_notification_content(
                instance_id, notification_id, body=body, request_options=request_options
            ),
        )

    def update_user_notification_status(
        self,
        instance_id: str,
        notification_id: str,
        user_id: str,
        *,
        x_amz_last_modified_time: RFC3339DateTime | None = None,
        x_amz_last_modified_region: str | None = None,
        body: UsersNotificationsNotificationIdRequest | UsersNotificationsNotificationIdRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the status of a notification for a specific user, such as marking it as read or hidden. Users can
        only update notification status for notifications that have been sent to them. READ status deprioritizes the
        notification and greys it out, while HIDDEN status removes it from the notification widget.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            notification_id: The unique identifier for the notification.
            user_id: The identifier of the user whose notification status is being updated.
            x_amz_last_modified_time: The timestamp when the notification status was last modified. Used for
                cross-region replication and optimistic locking.
            x_amz_last_modified_region: The AWS Region where the notification status was last modified. Used for
                cross-region replication.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_user_notification_status(
                instance_id,
                notification_id,
                user_id,
                x_amz_last_modified_time=x_amz_last_modified_time,
                x_amz_last_modified_region=x_amz_last_modified_region,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> NotificationsWithRawResponse:
        return self._with_raw_response


class AsyncNotifications:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncNotificationsWithRawResponse(client, server, auth)

    async def create_notification(
        self,
        instance_id: str,
        *,
        body: NotificationsRequest | NotificationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateNotificationResponse:
        """Creates a new notification to be delivered to specified recipients. Notifications can include localized
        content with links, and an optional expiration time. Recipients can be specified as individual user ARNs or
        instance ARNs to target all users in an instance.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException InternalServiceException
                InvalidParameterException; InvalidRequestException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException |
                DuplicateResourceException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_notification(instance_id, body=body, request_options=request_options)
        )

    async def delete_notification(
        self, instance_id: str, notification_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a notification. Once deleted, the notification is no longer visible to all users and cannot be
        managed through the Admin Website or APIs.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            notification_id: The unique identifier for the notification to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_notification(
                instance_id, notification_id, request_options=request_options
            ),
        )

    async def describe_notification(
        self, instance_id: str, notification_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeNotificationResponse:
        """Retrieves detailed information about a specific notification, including its content, priority, recipients,
        and metadata.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            notification_id: The unique identifier for the notification.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.describe_notification(
                instance_id, notification_id, request_options=request_options
            ),
        )

    async def list_notifications(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListNotificationsResponse:
        """Retrieves a paginated list of all notifications in the Amazon Connect instance.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            next_token: The token for the next set of results. Use the value returned in the previous response to
                retrieve the next page of results.
            max_results: The maximum number of results to return per page. Valid range is 1-100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_notifications(
                instance_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_user_notifications(
        self,
        instance_id: str,
        user_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListUserNotificationsResponse:
        """Retrieves a paginated list of notifications for a specific user, including the notification status for that
        user.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            user_id: The identifier of the user.
            next_token: The token for the next set of results. Use the value returned in the previous response to
                retrieve the next page of results.
            max_results: The maximum number of results to return per page. Valid range is 1-1000.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_user_notifications(
                instance_id, user_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_notification_content(
        self,
        instance_id: str,
        notification_id: str,
        *,
        body: (
            NotificationsRequestUpdateNotificationContent | NotificationsRequestUpdateNotificationContentDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the localized content of an existing notification. This operation applies to all users for whom the
        notification was sent.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            notification_id: The unique identifier for the notification to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_notification_content(
                instance_id, notification_id, body=body, request_options=request_options
            ),
        )

    async def update_user_notification_status(
        self,
        instance_id: str,
        notification_id: str,
        user_id: str,
        *,
        x_amz_last_modified_time: RFC3339DateTime | None = None,
        x_amz_last_modified_region: str | None = None,
        body: UsersNotificationsNotificationIdRequest | UsersNotificationsNotificationIdRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the status of a notification for a specific user, such as marking it as read or hidden. Users can
        only update notification status for notifications that have been sent to them. READ status deprioritizes the
        notification and greys it out, while HIDDEN status removes it from the notification widget.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            notification_id: The unique identifier for the notification.
            user_id: The identifier of the user whose notification status is being updated.
            x_amz_last_modified_time: The timestamp when the notification status was last modified. Used for
                cross-region replication and optimistic locking.
            x_amz_last_modified_region: The AWS Region where the notification status was last modified. Used for
                cross-region replication.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_user_notification_status(
                instance_id,
                notification_id,
                user_id,
                x_amz_last_modified_time=x_amz_last_modified_time,
                x_amz_last_modified_region=x_amz_last_modified_region,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncNotificationsWithRawResponse:
        return self._with_raw_response


class NotificationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_notification(
        self,
        instance_id: str,
        *,
        body: NotificationsRequest | NotificationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateNotificationResponse, CreateNotificationErrorBody]:
        """Creates a new notification to be delivered to specified recipients. Notifications can include localized
        content with links, and an optional expiration time. Recipients can be specified as individual user ARNs or
        instance ARNs to target all users in an instance.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/notifications/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[NotificationsRequest | NotificationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateNotificationResponse],
            error_mapper=create_notification_error_mapper,
            request_options=request_options,
        )

    def delete_notification(
        self, instance_id: str, notification_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteNotificationErrorBody]:
        """Deletes a notification. Once deleted, the notification is no longer visible to all users and cannot be
        managed through the Admin Website or APIs.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            notification_id: The unique identifier for the notification to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/notifications/{InstanceId}/{NotificationId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("NotificationId", notification_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_notification_error_mapper,
            request_options=request_options,
        )

    def describe_notification(
        self, instance_id: str, notification_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeNotificationResponse, DescribeNotificationErrorBody]:
        """Retrieves detailed information about a specific notification, including its content, priority, recipients,
        and metadata.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            notification_id: The unique identifier for the notification.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/notifications/{InstanceId}/{NotificationId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("NotificationId", notification_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeNotificationResponse],
            error_mapper=describe_notification_error_mapper,
            request_options=request_options,
        )

    def list_notifications(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNotificationsResponse, ListNotificationsErrorBody]:
        """Retrieves a paginated list of all notifications in the Amazon Connect instance.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            next_token: The token for the next set of results. Use the value returned in the previous response to
                retrieve the next page of results.
            max_results: The maximum number of results to return per page. Valid range is 1-100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/notifications/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListNotificationsResponse],
            error_mapper=list_notifications_error_mapper,
            request_options=request_options,
        )

    def list_user_notifications(
        self,
        instance_id: str,
        user_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListUserNotificationsResponse, ListUserNotificationsErrorBody]:
        """Retrieves a paginated list of notifications for a specific user, including the notification status for that
        user.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            user_id: The identifier of the user.
            next_token: The token for the next set of results. Use the value returned in the previous response to
                retrieve the next page of results.
            max_results: The maximum number of results to return per page. Valid range is 1-1000.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/users/{InstanceId}/{UserId}/notifications"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("UserId", user_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListUserNotificationsResponse],
            error_mapper=list_user_notifications_error_mapper,
            request_options=request_options,
        )

    def update_notification_content(
        self,
        instance_id: str,
        notification_id: str,
        *,
        body: (
            NotificationsRequestUpdateNotificationContent | NotificationsRequestUpdateNotificationContentDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateNotificationContentErrorBody]:
        """Updates the localized content of an existing notification. This operation applies to all users for whom the
        notification was sent.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            notification_id: The unique identifier for the notification to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/notifications/{InstanceId}/{NotificationId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("NotificationId", notification_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                NotificationsRequestUpdateNotificationContent | NotificationsRequestUpdateNotificationContentDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_notification_content_error_mapper,
            request_options=request_options,
        )

    def update_user_notification_status(
        self,
        instance_id: str,
        notification_id: str,
        user_id: str,
        *,
        x_amz_last_modified_time: RFC3339DateTime | None = None,
        x_amz_last_modified_region: str | None = None,
        body: UsersNotificationsNotificationIdRequest | UsersNotificationsNotificationIdRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateUserNotificationStatusErrorBody]:
        """Updates the status of a notification for a specific user, such as marking it as read or hidden. Users can
        only update notification status for notifications that have been sent to them. READ status deprioritizes the
        notification and greys it out, while HIDDEN status removes it from the notification widget.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            notification_id: The unique identifier for the notification.
            user_id: The identifier of the user whose notification status is being updated.
            x_amz_last_modified_time: The timestamp when the notification status was last modified. Used for
                cross-region replication and optimistic locking.
            x_amz_last_modified_region: The AWS Region where the notification status was last modified. Used for
                cross-region replication.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/users/{InstanceId}/{UserId}/notifications/{NotificationId}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("NotificationId", notification_id),
                param[str]("UserId", user_id),
            ],
            headers=[
                param[RFC3339DateTime | None]("x-amz-last-modified-time", x_amz_last_modified_time),
                param[str | None]("x-amz-last-modified-region", x_amz_last_modified_region),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[
                UsersNotificationsNotificationIdRequest | UsersNotificationsNotificationIdRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_user_notification_status_error_mapper,
            request_options=request_options,
        )


class AsyncNotificationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_notification(
        self,
        instance_id: str,
        *,
        body: NotificationsRequest | NotificationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateNotificationResponse, CreateNotificationErrorBody]:
        """Creates a new notification to be delivered to specified recipients. Notifications can include localized
        content with links, and an optional expiration time. Recipients can be specified as individual user ARNs or
        instance ARNs to target all users in an instance.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/notifications/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[NotificationsRequest | NotificationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateNotificationResponse],
            error_mapper=create_notification_error_mapper,
            request_options=request_options,
        )

    async def delete_notification(
        self, instance_id: str, notification_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteNotificationErrorBody]:
        """Deletes a notification. Once deleted, the notification is no longer visible to all users and cannot be
        managed through the Admin Website or APIs.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            notification_id: The unique identifier for the notification to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/notifications/{InstanceId}/{NotificationId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("NotificationId", notification_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_notification_error_mapper,
            request_options=request_options,
        )

    async def describe_notification(
        self, instance_id: str, notification_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeNotificationResponse, DescribeNotificationErrorBody]:
        """Retrieves detailed information about a specific notification, including its content, priority, recipients,
        and metadata.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            notification_id: The unique identifier for the notification.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/notifications/{InstanceId}/{NotificationId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("NotificationId", notification_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeNotificationResponse],
            error_mapper=describe_notification_error_mapper,
            request_options=request_options,
        )

    async def list_notifications(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNotificationsResponse, ListNotificationsErrorBody]:
        """Retrieves a paginated list of all notifications in the Amazon Connect instance.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            next_token: The token for the next set of results. Use the value returned in the previous response to
                retrieve the next page of results.
            max_results: The maximum number of results to return per page. Valid range is 1-100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/notifications/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListNotificationsResponse],
            error_mapper=list_notifications_error_mapper,
            request_options=request_options,
        )

    async def list_user_notifications(
        self,
        instance_id: str,
        user_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListUserNotificationsResponse, ListUserNotificationsErrorBody]:
        """Retrieves a paginated list of notifications for a specific user, including the notification status for that
        user.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            user_id: The identifier of the user.
            next_token: The token for the next set of results. Use the value returned in the previous response to
                retrieve the next page of results.
            max_results: The maximum number of results to return per page. Valid range is 1-1000.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/users/{InstanceId}/{UserId}/notifications"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("UserId", user_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListUserNotificationsResponse],
            error_mapper=list_user_notifications_error_mapper,
            request_options=request_options,
        )

    async def update_notification_content(
        self,
        instance_id: str,
        notification_id: str,
        *,
        body: (
            NotificationsRequestUpdateNotificationContent | NotificationsRequestUpdateNotificationContentDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateNotificationContentErrorBody]:
        """Updates the localized content of an existing notification. This operation applies to all users for whom the
        notification was sent.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            notification_id: The unique identifier for the notification to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/notifications/{InstanceId}/{NotificationId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("NotificationId", notification_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                NotificationsRequestUpdateNotificationContent | NotificationsRequestUpdateNotificationContentDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_notification_content_error_mapper,
            request_options=request_options,
        )

    async def update_user_notification_status(
        self,
        instance_id: str,
        notification_id: str,
        user_id: str,
        *,
        x_amz_last_modified_time: RFC3339DateTime | None = None,
        x_amz_last_modified_region: str | None = None,
        body: UsersNotificationsNotificationIdRequest | UsersNotificationsNotificationIdRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateUserNotificationStatusErrorBody]:
        """Updates the status of a notification for a specific user, such as marking it as read or hidden. Users can
        only update notification status for notifications that have been sent to them. READ status deprioritizes the
        notification and greys it out, while HIDDEN status removes it from the notification widget.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            notification_id: The unique identifier for the notification.
            user_id: The identifier of the user whose notification status is being updated.
            x_amz_last_modified_time: The timestamp when the notification status was last modified. Used for
                cross-region replication and optimistic locking.
            x_amz_last_modified_region: The AWS Region where the notification status was last modified. Used for
                cross-region replication.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/users/{InstanceId}/{UserId}/notifications/{NotificationId}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("NotificationId", notification_id),
                param[str]("UserId", user_id),
            ],
            headers=[
                param[RFC3339DateTime | None]("x-amz-last-modified-time", x_amz_last_modified_time),
                param[str | None]("x-amz-last-modified-region", x_amz_last_modified_region),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[
                UsersNotificationsNotificationIdRequest | UsersNotificationsNotificationIdRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_user_notification_status_error_mapper,
            request_options=request_options,
        )

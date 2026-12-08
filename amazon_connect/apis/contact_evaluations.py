from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.delete_contact_evaluation_error import (
    DeleteContactEvaluationErrorBody,
    delete_contact_evaluation_error_mapper,
)
from ..errors.describe_contact_evaluation_error import (
    DescribeContactEvaluationErrorBody,
    describe_contact_evaluation_error_mapper,
)
from ..errors.list_contact_evaluations_error import (
    ListContactEvaluationsErrorBody,
    list_contact_evaluations_error_mapper,
)
from ..errors.start_contact_evaluation_error import (
    StartContactEvaluationErrorBody,
    start_contact_evaluation_error_mapper,
)
from ..errors.update_contact_evaluation_error import (
    UpdateContactEvaluationErrorBody,
    update_contact_evaluation_error_mapper,
)
from ..models.contact_evaluations_request import ContactEvaluationsRequest, ContactEvaluationsRequestDict
from ..models.contact_evaluations_request_start_contact_evaluation import (
    ContactEvaluationsRequestStartContactEvaluation,
    ContactEvaluationsRequestStartContactEvaluationDict,
)
from ..models.describe_contact_evaluation_response import DescribeContactEvaluationResponse
from ..models.list_contact_evaluations_response import ListContactEvaluationsResponse
from ..models.start_contact_evaluation_response import StartContactEvaluationResponse
from ..models.update_contact_evaluation_response import UpdateContactEvaluationResponse
from ..server.server import Server


class ContactEvaluations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ContactEvaluationsWithRawResponse(client, server, auth)

    def delete_contact_evaluation(
        self, instance_id: str, evaluation_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a contact evaluation in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            evaluation_id: A unique identifier for the contact evaluation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException ResourceConflictException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ResourceConflictException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_contact_evaluation(
                instance_id, evaluation_id, request_options=request_options
            ),
        )

    def describe_contact_evaluation(
        self, instance_id: str, evaluation_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeContactEvaluationResponse:
        """Describes a contact evaluation in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            evaluation_id: A unique identifier for the contact evaluation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidParameterException | ResourceNotFoundException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_contact_evaluation(
                instance_id, evaluation_id, request_options=request_options
            ),
        )

    def list_contact_evaluations(
        self,
        instance_id: str,
        contact_id: str,
        *,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListContactEvaluationsResponse:
        """Lists contact evaluations in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact in this instance of Connect Customer.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results. This is not expected to be set because the value
                returned in the previous response is always null.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidParameterException | ResourceNotFoundException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.list_contact_evaluations(
                instance_id, contact_id, next_token=next_token, request_options=request_options
            ),
        )

    def start_contact_evaluation(
        self,
        instance_id: str,
        *,
        body: (
            ContactEvaluationsRequestStartContactEvaluation | ContactEvaluationsRequestStartContactEvaluationDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartContactEvaluationResponse:
        """Starts an empty evaluation in the specified Connect Customer instance, using the given evaluation form for
        the particular contact. The evaluation form version used for the contact evaluation corresponds to the currently
        activated version. If no version is activated for the evaluation form, the contact evaluation cannot be started.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException ResourceConflictException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``InvalidParameterException | ServiceQuotaExceededException | ResourceNotFoundException |
                ResourceConflictException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.start_contact_evaluation(instance_id, body=body, request_options=request_options)
        )

    def update_contact_evaluation(
        self,
        instance_id: str,
        evaluation_id: str,
        *,
        body: ContactEvaluationsRequest | ContactEvaluationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateContactEvaluationResponse:
        """Updates details about a contact evaluation in the specified Connect Customer instance. A contact evaluation
        must be in draft state. Answers included in the request are merged with existing answers for the given
        evaluation. An answer or note can be deleted by passing an empty object ({}) to the question identifier.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            evaluation_id: A unique identifier for the contact evaluation.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException ResourceConflictException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ResourceConflictException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_contact_evaluation(
                instance_id, evaluation_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ContactEvaluationsWithRawResponse:
        return self._with_raw_response


class AsyncContactEvaluations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncContactEvaluationsWithRawResponse(client, server, auth)

    async def delete_contact_evaluation(
        self, instance_id: str, evaluation_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a contact evaluation in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            evaluation_id: A unique identifier for the contact evaluation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException ResourceConflictException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ResourceConflictException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_contact_evaluation(
                instance_id, evaluation_id, request_options=request_options
            ),
        )

    async def describe_contact_evaluation(
        self, instance_id: str, evaluation_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeContactEvaluationResponse:
        """Describes a contact evaluation in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            evaluation_id: A unique identifier for the contact evaluation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidParameterException | ResourceNotFoundException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_contact_evaluation(
                instance_id, evaluation_id, request_options=request_options
            ),
        )

    async def list_contact_evaluations(
        self,
        instance_id: str,
        contact_id: str,
        *,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListContactEvaluationsResponse:
        """Lists contact evaluations in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact in this instance of Connect Customer.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results. This is not expected to be set because the value
                returned in the previous response is always null.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidParameterException | ResourceNotFoundException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_contact_evaluations(
                instance_id, contact_id, next_token=next_token, request_options=request_options
            ),
        )

    async def start_contact_evaluation(
        self,
        instance_id: str,
        *,
        body: (
            ContactEvaluationsRequestStartContactEvaluation | ContactEvaluationsRequestStartContactEvaluationDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartContactEvaluationResponse:
        """Starts an empty evaluation in the specified Connect Customer instance, using the given evaluation form for
        the particular contact. The evaluation form version used for the contact evaluation corresponds to the currently
        activated version. If no version is activated for the evaluation form, the contact evaluation cannot be started.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException ResourceConflictException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``InvalidParameterException | ServiceQuotaExceededException | ResourceNotFoundException |
                ResourceConflictException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_contact_evaluation(
                instance_id, body=body, request_options=request_options
            ),
        )

    async def update_contact_evaluation(
        self,
        instance_id: str,
        evaluation_id: str,
        *,
        body: ContactEvaluationsRequest | ContactEvaluationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateContactEvaluationResponse:
        """Updates details about a contact evaluation in the specified Connect Customer instance. A contact evaluation
        must be in draft state. Answers included in the request are merged with existing answers for the given
        evaluation. An answer or note can be deleted by passing an empty object ({}) to the question identifier.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            evaluation_id: A unique identifier for the contact evaluation.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException ResourceConflictException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ResourceConflictException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_contact_evaluation(
                instance_id, evaluation_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncContactEvaluationsWithRawResponse:
        return self._with_raw_response


class ContactEvaluationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_contact_evaluation(
        self, instance_id: str, evaluation_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteContactEvaluationErrorBody]:
        """Deletes a contact evaluation in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            evaluation_id: A unique identifier for the contact evaluation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/contact-evaluations/{InstanceId}/{EvaluationId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("EvaluationId", evaluation_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_contact_evaluation_error_mapper,
            request_options=request_options,
        )

    def describe_contact_evaluation(
        self, instance_id: str, evaluation_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeContactEvaluationResponse, DescribeContactEvaluationErrorBody]:
        """Describes a contact evaluation in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            evaluation_id: A unique identifier for the contact evaluation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contact-evaluations/{InstanceId}/{EvaluationId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("EvaluationId", evaluation_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeContactEvaluationResponse],
            error_mapper=describe_contact_evaluation_error_mapper,
            request_options=request_options,
        )

    def list_contact_evaluations(
        self,
        instance_id: str,
        contact_id: str,
        *,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListContactEvaluationsResponse, ListContactEvaluationsErrorBody]:
        """Lists contact evaluations in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact in this instance of Connect Customer.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results. This is not expected to be set because the value
                returned in the previous response is always null.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contact-evaluations/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[str]("contactId", contact_id), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListContactEvaluationsResponse],
            error_mapper=list_contact_evaluations_error_mapper,
            request_options=request_options,
        )

    def start_contact_evaluation(
        self,
        instance_id: str,
        *,
        body: (
            ContactEvaluationsRequestStartContactEvaluation | ContactEvaluationsRequestStartContactEvaluationDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartContactEvaluationResponse, StartContactEvaluationErrorBody]:
        """Starts an empty evaluation in the specified Connect Customer instance, using the given evaluation form for
        the particular contact. The evaluation form version used for the contact evaluation corresponds to the currently
        activated version. If no version is activated for the evaluation form, the contact evaluation cannot be started.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact-evaluations/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    ContactEvaluationsRequestStartContactEvaluation
                    | ContactEvaluationsRequestStartContactEvaluationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartContactEvaluationResponse],
            error_mapper=start_contact_evaluation_error_mapper,
            request_options=request_options,
        )

    def update_contact_evaluation(
        self,
        instance_id: str,
        evaluation_id: str,
        *,
        body: ContactEvaluationsRequest | ContactEvaluationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateContactEvaluationResponse, UpdateContactEvaluationErrorBody]:
        """Updates details about a contact evaluation in the specified Connect Customer instance. A contact evaluation
        must be in draft state. Answers included in the request are merged with existing answers for the given
        evaluation. An answer or note can be deleted by passing an empty object ({}) to the question identifier.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            evaluation_id: A unique identifier for the contact evaluation.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact-evaluations/{InstanceId}/{EvaluationId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("EvaluationId", evaluation_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactEvaluationsRequest | ContactEvaluationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateContactEvaluationResponse],
            error_mapper=update_contact_evaluation_error_mapper,
            request_options=request_options,
        )


class AsyncContactEvaluationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_contact_evaluation(
        self, instance_id: str, evaluation_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteContactEvaluationErrorBody]:
        """Deletes a contact evaluation in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            evaluation_id: A unique identifier for the contact evaluation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/contact-evaluations/{InstanceId}/{EvaluationId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("EvaluationId", evaluation_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_contact_evaluation_error_mapper,
            request_options=request_options,
        )

    async def describe_contact_evaluation(
        self, instance_id: str, evaluation_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeContactEvaluationResponse, DescribeContactEvaluationErrorBody]:
        """Describes a contact evaluation in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            evaluation_id: A unique identifier for the contact evaluation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contact-evaluations/{InstanceId}/{EvaluationId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("EvaluationId", evaluation_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeContactEvaluationResponse],
            error_mapper=describe_contact_evaluation_error_mapper,
            request_options=request_options,
        )

    async def list_contact_evaluations(
        self,
        instance_id: str,
        contact_id: str,
        *,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListContactEvaluationsResponse, ListContactEvaluationsErrorBody]:
        """Lists contact evaluations in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact in this instance of Connect Customer.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results. This is not expected to be set because the value
                returned in the previous response is always null.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contact-evaluations/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[str]("contactId", contact_id), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListContactEvaluationsResponse],
            error_mapper=list_contact_evaluations_error_mapper,
            request_options=request_options,
        )

    async def start_contact_evaluation(
        self,
        instance_id: str,
        *,
        body: (
            ContactEvaluationsRequestStartContactEvaluation | ContactEvaluationsRequestStartContactEvaluationDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartContactEvaluationResponse, StartContactEvaluationErrorBody]:
        """Starts an empty evaluation in the specified Connect Customer instance, using the given evaluation form for
        the particular contact. The evaluation form version used for the contact evaluation corresponds to the currently
        activated version. If no version is activated for the evaluation form, the contact evaluation cannot be started.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact-evaluations/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    ContactEvaluationsRequestStartContactEvaluation
                    | ContactEvaluationsRequestStartContactEvaluationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartContactEvaluationResponse],
            error_mapper=start_contact_evaluation_error_mapper,
            request_options=request_options,
        )

    async def update_contact_evaluation(
        self,
        instance_id: str,
        evaluation_id: str,
        *,
        body: ContactEvaluationsRequest | ContactEvaluationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateContactEvaluationResponse, UpdateContactEvaluationErrorBody]:
        """Updates details about a contact evaluation in the specified Connect Customer instance. A contact evaluation
        must be in draft state. Answers included in the request are merged with existing answers for the given
        evaluation. An answer or note can be deleted by passing an empty object ({}) to the question identifier.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            evaluation_id: A unique identifier for the contact evaluation.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact-evaluations/{InstanceId}/{EvaluationId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("EvaluationId", evaluation_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactEvaluationsRequest | ContactEvaluationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateContactEvaluationResponse],
            error_mapper=update_contact_evaluation_error_mapper,
            request_options=request_options,
        )

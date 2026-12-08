<!-- Generated file — do not edit; regenerated with the SDK. -->

# SpeakerApi — operations

Accessor: `client.speaker_api` · Source: `amazon_connect/apis/speaker_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.speaker_api.delete_speaker

- **Route**: `POST /#DeleteSpeaker`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def delete_speaker(x_amz_target: XAmzTargetAmazonConnectServiceSpeakerApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteSpeakerErrorBody]`
- **Error**: `DeleteSpeakerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonConnectServiceSpeakerApiOrStr` | `amazon_connect/models/enums/x_amz_target_amazon_connect_service_speaker_api.py` |
| `DeleteSpeakerErrorBody` | `amazon_connect/errors/delete_speaker_error.py` |

### client.speaker_api.describe_speaker

- **Route**: `POST /#DescribeSpeaker`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def describe_speaker(x_amz_target: XAmzTargetDescribeSpeakerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeSpeakerErrorBody]`
- **Error**: `DescribeSpeakerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeSpeakerOrStr` | `amazon_connect/models/enums/x_amz_target_describe_speaker.py` |
| `DescribeSpeakerErrorBody` | `amazon_connect/errors/describe_speaker_error.py` |

### client.speaker_api.list_speakers

- **Route**: `POST /#ListSpeakers`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def list_speakers(x_amz_target: XAmzTargetListSpeakersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListSpeakersErrorBody]`
- **Error**: `ListSpeakersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListSpeakersOrStr` | `amazon_connect/models/enums/x_amz_target_list_speakers.py` |
| `ListSpeakersErrorBody` | `amazon_connect/errors/list_speakers_error.py` |


# Generated from spec/openapi.json by scripts/generate.py. Do not edit.

from typing import Any

from typing_extensions import Literal, NotRequired, TypedDict

__all__ = [
    "ARCHITECTURES",
    "Account",
    "AccountGems",
    "AnimaConfig",
    "Architecture",
    "ArchitectureId",
    "ArchitectureImageInputs",
    "ArchitectureImageInputsReferences",
    "ArchitectureInfo",
    "ArchitectureInputSchema",
    "ArchitectureList",
    "ArchitectureMentions",
    "ArchitectureVideoInputs",
    "Character",
    "CharacterList",
    "CherryConfig",
    "ChromaConfig",
    "CreateCharacterRequest",
    "CreateReferenceRequest",
    "ElevenMusicConfig",
    "ElevenSpeechConfig",
    "ErrorBody",
    "ErrorBodyError",
    "ErrorCode",
    "Flux2Config",
    "GenerateConfig",
    "GenerationRequest",
    "GenerationRequestBilling",
    "GenerationRequestError",
    "GenerationRequestResult",
    "GenerationRequestResultModeration",
    "GenerationRequestResultsItem",
    "GenerationRequestResultsItemModeration",
    "GptImage2Config",
    "GrokImageConfig",
    "GrokVideoConfig",
    "GuavaConfig",
    "HappywanConfig",
    "HidreamConfig",
    "Krea2Config",
    "LemonConfig",
    "LtxVideoConfig",
    "MagejutsuConfig",
    "MagiConfig",
    "MangoConfig",
    "MelonConfig",
    "MinimaxH3Config",
    "MinimaxH3ImageConfig",
    "MinimaxMusicConfig",
    "MossImageConfig",
    "MuseVideoConfig",
    "NanoBananaV2Config",
    "PhotoshootConfig",
    "PixverseVideoConfig",
    "PlumConfig",
    "ProviderBlockReason",
    "Reference",
    "ReferenceList",
    "SdxlPlusConfig",
    "SeedAudioConfig",
    "SeedTtsConfig",
    "SeedanceConfig",
    "SeedreamConfig",
    "ShotsConfig",
    "StableDiffusionV15Config",
    "StableDiffusionV35LargeConfig",
    "StableDiffusionXlConfig",
    "UploadRequest",
    "UploadTicket",
    "Wan22Config",
    "Wan3Config",
    "ZImageConfig",
]

ErrorCode = Literal["unauthorized", "invalid_request", "invalid_config", "architecture_not_found", "architecture_retired", "request_not_found", "character_not_found", "reference_not_found", "not_found", "insufficient_gems", "payment_required", "forbidden", "content_blocked", "request_finished", "handle_taken", "too_many_requests", "generation_failed", "preprocess_refused", "input_unusable", "internal_error"]
"""Every error code the API documents. New codes may appear."""

ProviderBlockReason = Literal["likeness", "ip", "nsfw", "minors", "audio", "unspecified"]
"""Every reason the API documents for a model's provider refusing a request. New reasons may appear; treat an unknown one as `unspecified`."""

ArchitectureId = Literal["anima", "chroma", "flux2", "gpt_image_2", "grok_image", "guava", "hidream", "krea_2", "mango", "minimax_h3_image", "moss_image", "nano_banana_v2", "photoshoot", "sdxl_plus", "seedream", "shots", "stable_diffusion_v15", "stable_diffusion_v35_large", "stable_diffusion_xl", "z_image", "cherry", "grok_video", "happywan", "lemon", "ltx_video", "magejutsu", "magi", "melon", "minimax_h3", "muse_video", "pixverse_video", "plum", "seedance", "wan_3", "wan_22", "eleven_music", "eleven_speech", "minimax_music", "seed_audio", "seed_tts"]
"""The architectures this SDK version knows about."""


class GenerationRequestBilling(TypedDict):
    mode: Literal["gems"]
    """Every API request is paid in gems."""
    gems_charged: float
    """Gems debited for the request."""
    gems_refunded: NotRequired[float]
    """Gems returned to the account; present on failed requests, and on an image set that completed with fewer `results` than it ordered (the missing share of its price)."""


class GenerationRequestResultModeration(TypedDict):
    """Moderation flags on the output."""
    nsfw: bool
    """Whether moderation flagged the output as NSFW."""


class GenerationRequestResult(TypedDict):
    id: str
    """The output's id: the request's own for its first output, and its own for each further one. Pass it as `result_id` to act on that output."""
    type: Literal["image", "video", "audio"]
    """The media type of the output."""
    url: str
    """Where to download the output."""
    width: int
    """Output width in pixels; 0 for audio."""
    height: int
    """Output height in pixels; 0 for audio."""
    seed: int
    """The seed the generation ran with."""
    expires_at: str | None
    """When `url` stops working: 30 days after the request for temporary media, or null for permanent media."""
    moderation: GenerationRequestResultModeration
    """Moderation flags on the output."""
    angle: NotRequired[str]
    """On a photo of a Shots set: the camera angle it was taken from, one of the `angles` ordered."""


class GenerationRequestResultsItemModeration(TypedDict):
    """Moderation flags on the output."""
    nsfw: bool
    """Whether moderation flagged the output as NSFW."""


class GenerationRequestResultsItem(TypedDict):
    id: str
    """The output's id: the request's own for its first output, and its own for each further one. Pass it as `result_id` to act on that output."""
    type: Literal["image", "video", "audio"]
    """The media type of the output."""
    url: str
    """Where to download the output."""
    width: int
    """Output width in pixels; 0 for audio."""
    height: int
    """Output height in pixels; 0 for audio."""
    seed: int
    """The seed the generation ran with."""
    expires_at: str | None
    """When `url` stops working: 30 days after the request for temporary media, or null for permanent media."""
    moderation: GenerationRequestResultsItemModeration
    """Moderation flags on the output."""
    angle: NotRequired[str]
    """On a photo of a Shots set: the camera angle it was taken from, one of the `angles` ordered."""


class GenerationRequestError(TypedDict):
    code: str
    """A stable error code."""
    message: str
    """What went wrong, for a person."""
    reason: NotRequired[str]
    """Present on `content_blocked` when the model's external provider refused the content, not Mage: `likeness` (a real person or celebrity), `ip` (copyrighted or trademarked material), `nsfw` (content past the model's own limit: sexual, violent, or otherwise sensitive), `minors` (may involve a minor), `audio` (the audio, usually copyrighted music or a real voice), or `unspecified` (the provider gave no reason). An open set: treat an unknown value as `unspecified`."""
    stage: NotRequired[Literal["input", "output"] | None]
    """With `reason`: `input` when the provider refused the prompt or input media, `output` when it refused the generated media, or null when it did not say."""


class GenerationRequest(TypedDict):
    request_id: str
    """The request id, also the id in `status_url` and `cancel_url`."""
    status: Literal["queued", "in_progress", "completed", "failed", "cancelled"]
    """`queued` and `in_progress` are live; `completed`, `failed`, and `cancelled` are final."""
    architecture: str
    """The architecture the request generates with."""
    model_id: str | None
    """The model variant, when the architecture has variants."""
    created_at: str
    """When the request was accepted."""
    updated_at: str
    """When the request last changed."""
    billing: GenerationRequestBilling
    result: GenerationRequestResult | None
    """The output once `status` is `completed` (the first of `results`), else null."""
    results: list[GenerationRequestResultsItem]
    """Every output once `status` is `completed`, in order: one for most models, and every photo of a multi-output model such as a photoshoot, the cover first, or a set of camera angles, each with its `angle`. Empty until then, and when the request failed or was cancelled."""
    error: GenerationRequestError | None
    """Why the request failed once `status` is `failed`, else null."""
    status_url: str
    """Poll this URL for the request."""
    cancel_url: str
    """POST to this URL to stop the request."""


class ErrorBodyError(TypedDict):
    """Further fields depend on the code."""
    code: str
    """A stable error code; treat an unknown code by its HTTP status."""
    message: str
    """What went wrong, for a person."""
    request_id: NotRequired[str]
    """The request the refusal belongs to, when one was recorded before the refusal."""
    gems_required: NotRequired[float]
    """The price of the refused generation, on `insufficient_gems`."""
    docs_url: NotRequired[str]
    """Where to read the API reference, on `not_found`."""
    handle: NotRequired[str]
    """The handle that is taken, on `handle_taken`."""


class ErrorBody(TypedDict):
    error: ErrorBodyError
    """Further fields depend on the code."""


class GenerateConfig(TypedDict):
    prompt: str
    """The text prompt. An `@handle` in it attaches one of your saved characters or references."""
    model_id: NotRequired[str]
    """The model variant; the architecture default when omitted."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    aspect_ratio: NotRequired[str]
    """The output aspect ratio as `W:H` (`16:9`), on models that have one; each model lists its ratios."""
    first_image: NotRequired[str]
    """The first frame image, on models that start a video from one. An https URL or a data URL."""
    last_image: NotRequired[str]
    """The last frame image, on models that end a video on one. An https URL or a data URL."""
    resolution: NotRequired[str]
    """The output resolution token, on models that offer one; each model lists its tokens."""
    duration: NotRequired[str]
    """The clip length in seconds as a token, on video and audio models that offer one; each model lists its tokens."""


class ArchitectureImageInputsReferences(TypedDict):
    field: str
    """The field the first reference image goes in."""
    additional_field: str | None
    """The list field further reference images go in, or null."""


class ArchitectureImageInputs(TypedDict):
    """The request field for each image role; an absent role is not supported."""
    first_frame: str | None
    """The field a first frame image goes in, or null."""
    last_frame: str | None
    """The field a last frame image goes in, or null."""
    references: ArchitectureImageInputsReferences | None
    """Reference image fields, or null when the architecture takes none."""


class ArchitectureVideoInputs(TypedDict):
    field: str
    """The field holding the source video or videos."""


class ArchitectureMentions(TypedDict):
    """Which saved characters and references a prompt may mention by `@handle`, per model variant."""
    characters: list[str]
    """Model ids whose prompts may mention `@character` handles; empty when none may."""
    references: list[str]
    """Model ids whose prompts may mention image `@reference` handles; empty when none may."""
    audio_references: list[str]
    """Model ids whose prompts may mention audio `@reference` handles; empty when none may."""
    max_audio_references: int
    """Audio references per request. On a model that also sends character voices, the voices share these slots. 0 when the model takes no audio references, which does not stop it sending voices."""
    max_audio_references_by_model: dict[str, int]
    """Per-variant overrides of `max_audio_references`, keyed by `model_id`; empty when every variant shares it."""
    character_voices: bool
    """Whether a mentioned character's voice is sent with its image, unless the request sets `use_character_voices` to false."""


class ArchitectureInputSchema(TypedDict):
    """The request body as JSON Schema (draft 2020-12), defaults folded in."""
    properties: dict[str, dict[str, Any]]
    required: list[str]


class Architecture(TypedDict):
    id: str
    """The architecture id, as used in its endpoint path."""
    name: str
    """The display name."""
    type: Literal["image", "video", "audio"]
    """What the architecture generates."""
    description: str
    """What the model is for and its usage rules."""
    image_inputs: ArchitectureImageInputs
    """The request field for each image role; an absent role is not supported."""
    video_inputs: ArchitectureVideoInputs | None
    """The source-video field, or null when the architecture takes no video."""
    base_config: dict[str, Any]
    """The default config every request starts from."""
    options: dict[str, list[str]]
    """Allowed tokens per adjustable field, across all variants."""
    options_by_model: dict[str, dict[str, list[str]]]
    """Per-variant narrowing of `options`, keyed by `model_id`; empty when variants share the lists."""
    mentions: ArchitectureMentions
    """Which saved characters and references a prompt may mention by `@handle`, per model variant."""
    max_images: int
    """Image inputs, characters, and references per request, which share one budget."""
    max_images_by_model: dict[str, int]
    """Per-variant overrides of `max_images`, keyed by `model_id`; empty when every variant shares it."""
    input_schema: ArchitectureInputSchema
    """The request body as JSON Schema (draft 2020-12), defaults folded in."""
    gems: float
    """The gem price of the default config."""
    generate_url: str
    """The endpoint to submit a generation to."""


class ArchitectureList(TypedDict):
    architectures: list[Architecture]


class AccountGems(TypedDict):
    balance: float
    """Gems available to the account."""


class Account(TypedDict):
    gems: AccountGems


class UploadRequest(TypedDict):
    content_type: Literal["image/jpeg", "image/png", "video/mp4", "video/quicktime", "video/webm", "audio/mpeg", "audio/mp3", "audio/wav", "audio/wave", "audio/x-wav"]
    """The media type of the file you will upload: an image or video for a generate request, or an audio clip for a character voice or an audio reference."""


class UploadTicket(TypedDict):
    upload_url: str
    """PUT the file here."""
    method: Literal["PUT"]
    headers: dict[str, str]
    """Headers the PUT must carry exactly; storage checks them against the signature."""
    url: str
    """The URL the file has once the PUT succeeds. Send it in any media field, or as `voice` or `audio` when creating a character or an audio reference."""
    content_type: str
    """The media type the PUT must declare."""
    max_bytes: int
    """The largest body the upload accepts: 100 MB."""
    upload_url_expires_at: str
    """When `upload_url` stops accepting the PUT."""
    url_expires_at: str
    """When the uploaded file is deleted: 30 days after the ticket."""


class Character(TypedDict):
    id: str
    """The character id, as `DELETE /v1/characters/{character_id}` takes it."""
    handle: str
    """Mention the character in a prompt as `@handle`."""
    name: str
    """The display name."""
    description: str | None
    """Your notes, or null."""
    image_url: str
    """The portrait."""
    voice_url: str | None
    """The processed voice clip, or null for a character without one."""
    visibility: Literal["public", "private"]
    """Characters created through the API are private; publishing happens in the app."""
    created_at: str
    """When it was created."""


class CharacterList(TypedDict):
    data: list[Character]
    """The page, newest first."""
    next_cursor: str | None
    """Send as `cursor` for the next page; null on the last page."""


class CreateCharacterRequest(TypedDict):
    name: str
    """The display name."""
    handle: NotRequired[str]
    """The `@handle` prompts mention it by: 1 to 15 lowercase letters, digits, underscores, or dashes, starting with a letter. Handles such as image1 and image2 are reserved for uploaded images. Derived from the name when omitted. Cannot be changed later."""
    image: str
    """The portrait: an https URL, an upload URL, or a data URL of a JPEG or PNG. Stored permanently with the character."""
    description: NotRequired[str]
    """Optional notes, for your own reference."""
    voice: NotRequired[str]
    """Optional voice clip: an https URL, an upload URL, or a data URL of an MP3 or WAV. Trimmed to 10 seconds and normalized, like a clip uploaded in the app."""


class Reference(TypedDict):
    id: str
    """The reference id, as `DELETE /v1/references/{reference_id}` takes it."""
    handle: str
    """Mention the reference in a prompt as `@handle`."""
    name: str
    """The display name."""
    kind: Literal["object", "location", "pose", "outfit", "audio"]
    """What the reference is."""
    description: str | None
    """Your notes, or null."""
    image_url: str | None
    """The image, for the four image kinds; null for an audio reference."""
    audio_url: str | None
    """The processed clip, for `kind: "audio"`; null otherwise."""
    created_at: str
    """When it was created."""


class ReferenceList(TypedDict):
    data: list[Reference]
    """The page, newest first."""
    next_cursor: str | None
    """Send as `cursor` for the next page; null on the last page."""


class CreateReferenceRequest(TypedDict):
    name: str
    """The display name."""
    handle: NotRequired[str]
    """The `@handle` prompts mention it by: 1 to 15 lowercase letters, digits, underscores, or dashes, starting with a letter. Handles such as image1 and image2 are reserved for uploaded images. Derived from the name when omitted. Cannot be changed later."""
    kind: Literal["object", "location", "pose", "outfit", "audio"]
    """What the reference is. The four image kinds take `image`; `audio` takes `audio`."""
    image: NotRequired[str]
    """The image, for the four image kinds: an https URL, an upload URL, or a data URL of a JPEG or PNG. Stored permanently with the reference."""
    audio: NotRequired[str]
    """The clip, for `kind: "audio"`: an https URL, an upload URL, or a data URL of an MP3 or WAV. Trimmed to 15 seconds and normalized, like a clip uploaded in the app."""
    description: NotRequired[str]
    """Optional notes, for your own reference."""


class AnimaConfig(TypedDict):
    """A partial config for Anima. Sent to `POST /v1/anima/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["anima-v1"]]
    """The model variant to generate with. Default: `"anima-v1"`."""
    aspect_ratio: NotRequired[Literal["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"]]
    """Aspect ratio as `W:H`. Default: `"4:5"`."""
    resolution: NotRequired[Literal["1k", "2k"]]
    """Output resolution token. Default: `"1k"`."""
    scheduler: NotRequired[str]
    """Default: `"euler"`."""
    shift: NotRequired[float]
    """Default: `3`."""
    prompt_weighting: NotRequired[bool]
    """Default: `true`."""
    num_inference_steps: NotRequired[float]
    """Default: `30`."""
    guidance_scale: NotRequired[float]
    """Default: `5`."""


class ChromaConfig(TypedDict):
    """A partial config for Chroma. Sent to `POST /v1/chroma/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["chroma-v1-hd"]]
    """The model variant to generate with. Default: `"chroma-v1-hd"`."""
    aspect_ratio: NotRequired[Literal["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"]]
    """Aspect ratio as `W:H`. Default: `"4:5"`."""
    num_inference_steps: NotRequired[float]
    """Default: `40`."""
    guidance_scale: NotRequired[float]
    """Default: `3`."""


class Flux2Config(TypedDict):
    """A partial config for Flux 2. Sent to `POST /v1/flux2/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["flux2-dev"]]
    """The model variant to generate with. Default: `"flux2-dev"`."""
    aspect_ratio: NotRequired[Literal["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"]]
    """Aspect ratio as `W:H`. Default: `"4:5"`."""
    resolution: NotRequired[Literal["1k", "2k"]]
    """Output resolution token. Default: `"1k"`."""
    image: NotRequired[str]
    """The reference image. An https URL or a data URL."""
    additional_images: NotRequired[list[str]]
    """Additional reference images. Each an https URL or a data URL."""
    num_inference_steps: NotRequired[float]
    """Default: `28`."""
    guidance_scale: NotRequired[float]
    """Default: `4`."""


class GptImage2Config(TypedDict):
    """A partial config for GPT Image 2. Sent to `POST /v1/gpt_image_2/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["gpt-image-2", "gpt-image-2.5-flare", "gpt-image-2.5-sunburst", "gpt-image-2.6-flare", "gpt-image-2.6-sunburst"]]
    """The model variant to generate with. Default: `"gpt-image-2"`."""
    aspect_ratio: NotRequired[Literal["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"]]
    """Aspect ratio as `W:H`. Default: `"4:5"`."""
    resolution: NotRequired[Literal["1K", "2K"]]
    """Output resolution token. Default: `"1K"`."""
    output_format: NotRequired[Literal["jpeg", "gif"]]
    """The file to make: `jpeg` for a still, or `gif` for an animation on a GPT Image 2.6 model. Default: `"jpeg"`."""
    image: NotRequired[str]
    """The reference image. An https URL or a data URL."""
    additional_images: NotRequired[list[str]]
    """Additional reference images. Each an https URL or a data URL."""
    quality: NotRequired[str]
    """Default: `"low"`."""
    frame_count: NotRequired[float]
    """Default: `9`."""
    frame_duration_ms: NotRequired[float]
    """Default: `200`."""


class GrokImageConfig(TypedDict):
    """A partial config for Grok Image. Sent to `POST /v1/grok_image/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["grok-imagine-image", "grok-imagine-image-2.0"]]
    """The model variant to generate with. Default: `"grok-imagine-image-2.0"`."""
    aspect_ratio: NotRequired[Literal["1:1", "16:9", "9:16", "4:3", "3:4", "3:2", "2:3", "2:1", "1:2", "19.5:9", "9:19.5", "20:9", "9:20"]]
    """Aspect ratio as `W:H`. Default: `"1:1"`."""
    resolution: NotRequired[Literal["1k", "2k"]]
    """Output resolution token. Default: `"1k"`."""
    image: NotRequired[str]
    """The reference image. An https URL or a data URL."""
    additional_images: NotRequired[list[str]]
    """Additional reference images. Each an https URL or a data URL."""
    quality: NotRequired[str]
    """Default: `"medium"`."""


class GuavaConfig(TypedDict):
    """A partial config for Guava. Sent to `POST /v1/guava/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["guava", "guava-pro", "guava-pro-v1-5", "guava-2", "guava-2-pro"]]
    """The model variant to generate with. Default: `"guava"`."""
    aspect_ratio: NotRequired[Literal["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"]]
    """Aspect ratio as `W:H`. Default: `"4:5"`."""
    resolution: NotRequired[Literal["1K", "2K"]]
    """Output resolution token. Default: `"1K"`."""
    image: NotRequired[str]
    """The reference image. An https URL or a data URL."""
    additional_images: NotRequired[list[str]]
    """Additional reference images. Each an https URL or a data URL."""
    prompt_extend: NotRequired[bool]
    """Default: `false`."""


class HidreamConfig(TypedDict):
    """A partial config for HiDream. Sent to `POST /v1/hidream/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["hidream-fast"]]
    """The model variant to generate with. Default: `"hidream-fast"`."""
    aspect_ratio: NotRequired[Literal["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"]]
    """Aspect ratio as `W:H`. Default: `"4:5"`."""
    negative_prompt: NotRequired[str]
    """Default: `""`."""
    num_inference_steps: NotRequired[float]
    """Default: `16`."""
    guidance_scale: NotRequired[float]
    """Default: `0`."""


class Krea2Config(TypedDict):
    """A partial config for Krea 2. Sent to `POST /v1/krea_2/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["krea-2-turbo"]]
    """The model variant to generate with. Default: `"krea-2-turbo"`."""
    aspect_ratio: NotRequired[Literal["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"]]
    """Aspect ratio as `W:H`. Default: `"4:5"`."""
    resolution: NotRequired[Literal["1k", "2k"]]
    """Output resolution token. Default: `"1k"`."""
    scheduler: NotRequired[str]
    """Default: `"euler"`."""
    num_inference_steps: NotRequired[float]
    """Default: `8`."""
    guidance_scale: NotRequired[float]
    """Default: `0`."""


class MangoConfig(TypedDict):
    """A partial config for Mango. Sent to `POST /v1/mango/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["mango", "mango-v2", "mango-v3s", "mango-v3", "mango-v3-turbo", "mango-v4"]]
    """The model variant to generate with. Default: `"mango-v4"`."""
    aspect_ratio: NotRequired[Literal["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"]]
    """Aspect ratio as `W:H`. Default: `"4:5"`."""
    resolution: NotRequired[Literal["1K", "2K", "3K", "4K"]]
    """Output resolution token. Default: `"2K"`."""
    image: NotRequired[str]
    """The reference image. An https URL or a data URL."""
    additional_images: NotRequired[list[str]]
    """Additional reference images. Each an https URL or a data URL."""


class MinimaxH3ImageConfig(TypedDict):
    """A partial config for MiniMax H3 Image. Sent to `POST /v1/minimax_h3_image/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["minimax-h3-image"]]
    """The model variant to generate with. Default: `"minimax-h3-image"`."""
    aspect_ratio: NotRequired[Literal["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"]]
    """Aspect ratio as `W:H`. Default: `"4:5"`."""
    resolution: NotRequired[Literal["2k", "4k"]]
    """Output resolution token. Default: `"2k"`."""
    image: NotRequired[str]
    """The reference image. An https URL or a data URL."""
    additional_images: NotRequired[list[str]]
    """Additional reference images. Each an https URL or a data URL."""


class MossImageConfig(TypedDict):
    """A partial config for MOSS-Image. Sent to `POST /v1/moss_image/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["moss-image"]]
    """The model variant to generate with. Default: `"moss-image"`."""
    aspect_ratio: NotRequired[Literal["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"]]
    """Aspect ratio as `W:H`. Default: `"4:5"`."""
    resolution: NotRequired[Literal["1k", "2k"]]
    """Output resolution token. Default: `"1k"`."""
    num_inference_steps: NotRequired[float]
    """Default: `50`."""
    guidance_scale: NotRequired[float]
    """Default: `3`."""


class NanoBananaV2Config(TypedDict):
    """A partial config for Nano Banana 2. Sent to `POST /v1/nano_banana_v2/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["nano-banana-v3", "nano-banana-v2.1", "nano-banana-v2"]]
    """The model variant to generate with. Default: `"nano-banana-v3"`."""
    aspect_ratio: NotRequired[Literal["1:1", "1:4", "1:8", "3:2", "2:3", "3:4", "4:1", "4:3", "4:5", "5:4", "8:1", "9:16", "16:9", "21:9"]]
    """Aspect ratio as `W:H`. Default: `"1:1"`."""
    resolution: NotRequired[Literal["512", "1K", "2K", "4K", "8K"]]
    """Output resolution token. Default: `"1K"`."""
    thinking_level: NotRequired[Literal["minimal", "medium", "high"]]
    """One of the listed tokens. Default: `"minimal"`."""
    background: NotRequired[Literal["auto", "transparent", "opaque"]]
    """One of the listed tokens. Default: `"auto"`."""
    image: NotRequired[str]
    """The reference image. An https URL or a data URL."""
    additional_images: NotRequired[list[str]]
    """Additional reference images. Each an https URL or a data URL."""
    web_search: NotRequired[bool]
    """Default: `false`."""
    image_search: NotRequired[bool]
    """Default: `false`."""


class PhotoshootConfig(TypedDict):
    """A partial config for Photoshoot. Sent to `POST /v1/photoshoot/generate`."""
    prompt: NotRequired[str]
    """Optional directions; leave out to let the model decide. Default: `""`."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["photoshoot", "photoshoot-ultra", "photoshoot-plus", "photoshoot-lite"]]
    """The model variant to generate with. Default: `"photoshoot"`."""
    aspect_ratio: NotRequired[Literal["4:5", "1:1", "9:16", "2:3", "3:2", "16:9"]]
    """Aspect ratio as `W:H`. Default: `"4:5"`."""
    resolution: NotRequired[Literal["2K", "4K"]]
    """Output resolution token. Default: `"2K"`."""
    vibe: NotRequired[Literal["automatic", "custom", "auraFarming", "nightOutFlash", "oldMoney", "digicam", "mirrorSelfie", "goldenHour", "gymAesthetic", "bedAnywhere", "underwaterDream", "profilePics", "fairyTale", "sciFi", "autumnWalk", "moviePosters", "fantasyEpic", "lakeHouse", "anime", "aroundTheWorld", "magazineCovers", "yacht", "storeListing", "holidayCard", "socialFeed", "cherryBlossom", "stormySea", "editorial", "iceland", "snowDay", "poolside", "moods", "eighties", "tropical", "giantAndTiny", "forest", "stickerPack", "everyArtStyle", "filmStill", "alternateLives", "blackAndWhite", "perfumeAd", "flowerField", "tokyoNight", "desertRoadTrip", "adCampaign", "desertDunes", "slowMorning", "blackTie", "countryside", "kyotoGarden", "rainyWindow", "santorini", "renaissance", "westernFilm", "moonlight", "vacationAlbum", "hotelLobby", "alpineCabin", "privateJet", "parisMorning", "decades", "blueHour", "marrakech", "londonFog", "lisbon", "farmersMarket", "rooftopSunset", "skiTrip", "albumCovers"]]
    """One of the listed tokens. Default: `"automatic"`."""
    gender: NotRequired[Literal["auto", "woman", "man", "none"]]
    """One of the listed tokens. Default: `"auto"`."""
    outfit: NotRequired[Literal["original", "restyle", "own"]]
    """One of the listed tokens. Default: `"original"`."""
    image: NotRequired[str]
    """The reference image. An https URL or a data URL. Default: `""`."""
    additional_images: NotRequired[list[str]]
    """Additional reference images. Each an https URL or a data URL."""
    companion_images: NotRequired[list[str]]
    """Photos of a second person or pet in every photo. Each an https URL or a data URL."""
    look_images: NotRequired[list[str]]
    """Photos a `custom` vibe takes its look from. Each an https URL or a data URL."""
    count: NotRequired[float]
    """Default: `8`."""


class SdxlPlusConfig(TypedDict):
    """A partial config for SDXL Plus. Sent to `POST /v1/sdxl_plus/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[str]
    """The id of any SDXL Plus base model in Mage's model library: a public one, or one this account imported. A model its creator set up runs with that setup (its settings, prompt style, and negative prompt) wherever the request sets none, unless `use_recommended` is false. Default: `"6A35A7855770AE9820A3C931D4964C3817B6D9E3C6F9C4DABB5B3A94E5643B80"`."""
    use_recommended: NotRequired[bool]
    """Whether a model its creator set up runs with that setup (its settings, prompt style, and negative prompt) wherever the request sets none (the default), or exactly as sent."""
    aspect_ratio: NotRequired[Literal["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"]]
    """Aspect ratio as `W:H`. Default: `"4:5"`."""
    image: NotRequired[str]
    """The reference image. An https URL or a data URL."""
    negative_prompt: NotRequired[str]
    """Default: `""`."""
    num_inference_steps: NotRequired[float]
    """Default: `50`."""
    guidance_scale: NotRequired[float]
    """Default: `5`."""
    scheduler: NotRequired[str]
    """Default: `"euler"`."""
    prompt_embed_version: NotRequired[str]
    """Default: `"v1"`."""
    hires: NotRequired[bool]
    """Default: `true`."""
    hires_strength: NotRequired[float]
    """Default: `0.5`."""
    adetailer_face: NotRequired[bool]
    """Default: `true`."""
    adetailer_face_strength: NotRequired[float]
    """Default: `0.4`."""
    adetailer_face_blur: NotRequired[float]
    """Default: `4`."""
    adetailer_face_dilation: NotRequired[float]
    """Default: `4`."""
    adetailer_hands: NotRequired[bool]
    """Default: `true`."""
    adetailer_hands_strength: NotRequired[float]
    """Default: `0.4`."""
    adetailer_hands_blur: NotRequired[float]
    """Default: `4`."""
    adetailer_hands_dilation: NotRequired[float]
    """Default: `4`."""


class SeedreamConfig(TypedDict):
    """A partial config for Seedream. Sent to `POST /v1/seedream/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["seedream-4.0", "seedream-4.5", "seedream-5.0-lite", "seedream-5.0-pro", "seedream-5.0-flash", "seedream-5.5"]]
    """The model variant to generate with. Default: `"seedream-5.5"`."""
    aspect_ratio: NotRequired[Literal["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"]]
    """Aspect ratio as `W:H`. Default: `"4:5"`."""
    resolution: NotRequired[Literal["1K", "2K", "3K", "4K"]]
    """Output resolution token. Default: `"2K"`."""
    image: NotRequired[str]
    """The reference image. An https URL or a data URL."""
    additional_images: NotRequired[list[str]]
    """Additional reference images. Each an https URL or a data URL."""


class ShotsConfig(TypedDict):
    """A partial config for Shots. Sent to `POST /v1/shots/generate`."""
    prompt: NotRequired[str]
    """Optional directions; leave out to let the model decide. Default: `""`."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["shots", "shots-ultra", "shots-plus"]]
    """The model variant to generate with. Default: `"shots"`."""
    angles: NotRequired[list[Literal["front", "front-left", "left", "rear-left", "rear", "rear-right", "right", "front-right", "overhead", "macro", "low"]]]
    """The camera angles to photograph, each once. Left and right are the camera's as it faces the subject's front, so `left` shows a person's right side. Default: `["front", "left", "rear", "right"]`."""
    image: NotRequired[str]
    """The reference image. An https URL or a data URL. Default: `""`."""
    reverse: NotRequired[str]
    """A photo of the back, for the rear angles. An https URL or a data URL."""


class StableDiffusionV15Config(TypedDict):
    """A partial config for Stable Diffusion v1.5. Sent to `POST /v1/stable_diffusion_v15/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[str]
    """The id of any Stable Diffusion v1.5 base model in Mage's model library: a public one, or one this account imported. A model its creator set up runs with that setup (its settings, prompt style, and negative prompt) wherever the request sets none, unless `use_recommended` is false. Default: `"15012C538F503CE2EBFC2C8547B268C75CCDAFF7A281DB55399940FF1D70E21D"`."""
    use_recommended: NotRequired[bool]
    """Whether a model its creator set up runs with that setup (its settings, prompt style, and negative prompt) wherever the request sets none (the default), or exactly as sent."""
    aspect_ratio: NotRequired[Literal["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"]]
    """Aspect ratio as `W:H`. Default: `"4:5"`."""
    image: NotRequired[str]
    """The reference image. An https URL or a data URL."""
    negative_prompt: NotRequired[str]
    """Default: `""`."""
    num_inference_steps: NotRequired[float]
    """Default: `20`."""
    guidance_scale: NotRequired[float]
    """Default: `7.5`."""
    scheduler: NotRequired[str]
    """Default: `"kdpm2_karras"`."""


class StableDiffusionV35LargeConfig(TypedDict):
    """A partial config for Stable Diffusion v3.5 Large. Sent to `POST /v1/stable_diffusion_v35_large/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["sd-3-5-large"]]
    """The model variant to generate with. Default: `"sd-3-5-large"`."""
    aspect_ratio: NotRequired[Literal["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"]]
    """Aspect ratio as `W:H`. Default: `"4:5"`."""
    image: NotRequired[str]
    """The reference image. An https URL or a data URL."""
    negative_prompt: NotRequired[str]
    """Default: `""`."""
    num_inference_steps: NotRequired[float]
    """Default: `28`."""
    guidance_scale: NotRequired[float]
    """Default: `7.5`."""


class StableDiffusionXlConfig(TypedDict):
    """A partial config for Stable Diffusion XL. Sent to `POST /v1/stable_diffusion_xl/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[str]
    """The id of any Stable Diffusion XL base model in Mage's model library: a public one, or one this account imported. A model its creator set up runs with that setup (its settings, prompt style, and negative prompt) wherever the request sets none, unless `use_recommended` is false. Default: `"6A35A7855770AE9820A3C931D4964C3817B6D9E3C6F9C4DABB5B3A94E5643B80"`."""
    use_recommended: NotRequired[bool]
    """Whether a model its creator set up runs with that setup (its settings, prompt style, and negative prompt) wherever the request sets none (the default), or exactly as sent."""
    aspect_ratio: NotRequired[Literal["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"]]
    """Aspect ratio as `W:H`. Default: `"4:5"`."""
    image: NotRequired[str]
    """The reference image. An https URL or a data URL."""
    negative_prompt: NotRequired[str]
    """Default: `""`."""
    num_inference_steps: NotRequired[float]
    """Default: `30`."""
    guidance_scale: NotRequired[float]
    """Default: `7`."""
    prompt_embed_version: NotRequired[str]
    """Default: `"v1"`."""


class ZImageConfig(TypedDict):
    """A partial config for Z-Image. Sent to `POST /v1/z_image/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["z-image-turbo"]]
    """The model variant to generate with. Default: `"z-image-turbo"`."""
    aspect_ratio: NotRequired[Literal["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"]]
    """Aspect ratio as `W:H`. Default: `"4:5"`."""
    resolution: NotRequired[Literal["1k", "2k"]]
    """Output resolution token. Default: `"1k"`."""
    num_inference_steps: NotRequired[float]
    """Default: `9`."""
    guidance_scale: NotRequired[float]
    """Default: `0`."""


class CherryConfig(TypedDict):
    """A partial config for Cherry. Sent to `POST /v1/cherry/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["cherry-mini", "cherry", "cherry-pro", "cherry-2", "cherry-2-pro"]]
    """The model variant to generate with. Default: `"cherry-2-pro"`."""
    aspect_ratio: NotRequired[Literal["16:9", "9:16", "1:1"]]
    """Aspect ratio as `W:H`. Default: `"16:9"`."""
    resolution: NotRequired[Literal["480p", "720p", "1080p", "4k"]]
    """Output resolution token. Default: `"480p"`."""
    duration: NotRequired[Literal["4", "5", "8", "10", "15", "20", "25", "30"]]
    """Clip length in seconds, as a token. Default: `"4"`."""
    image: NotRequired[str]
    """The reference image. An https URL or a data URL."""
    additional_images: NotRequired[list[str]]
    """Additional reference images. Each an https URL or a data URL."""
    videos: NotRequired[list[str]]
    """The source videos. Each an https URL or a data URL."""
    draft: NotRequired[bool]
    """Make a draft: a 480p take that can be finished later, as the same take, at 1080p or 4k. Only on cherry-2-pro at 480p; ignored otherwise."""
    draft_source_id: NotRequired[str]
    """Finish a draft: the request id of one of your drafts, sent with the draft's own config and the `resolution` to finish it at (1080p or 4k)."""
    use_character_voices: NotRequired[bool]
    """Default: `true`."""


class GrokVideoConfig(TypedDict):
    """A partial config for Grok Video. Sent to `POST /v1/grok_video/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["grok-imagine-video"]]
    """The model variant to generate with. Default: `"grok-imagine-video"`."""
    aspect_ratio: NotRequired[Literal["1:1", "16:9", "9:16", "4:3", "3:4", "3:2", "2:3"]]
    """Aspect ratio as `W:H`. Default: `"16:9"`."""
    resolution: NotRequired[Literal["480p", "720p"]]
    """Output resolution token. Default: `"480p"`."""
    duration: NotRequired[Literal["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15"]]
    """Clip length in seconds, as a token. Default: `"5"`."""
    image: NotRequired[str]
    """The reference image. An https URL or a data URL."""
    additional_images: NotRequired[list[str]]
    """Additional reference images. Each an https URL or a data URL."""
    video: NotRequired[str]
    """The source video. An https URL or a data URL."""


class HappywanConfig(TypedDict):
    """A partial config for HappyWan. Sent to `POST /v1/happywan/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["happywan"]]
    """The model variant to generate with. Default: `"happywan"`."""
    aspect_ratio: NotRequired[Literal["21:9", "16:9", "4:3", "1:1", "3:4", "9:16"]]
    """Aspect ratio as `W:H`. Default: `"16:9"`."""
    resolution: NotRequired[Literal["480p", "720p", "1080p", "4k"]]
    """Output resolution token. Default: `"480p"`."""
    duration: NotRequired[Literal["2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "31", "32", "33", "34", "35", "36", "37", "38", "39", "40", "41", "42", "43", "44", "45"]]
    """Clip length in seconds, as a token. Default: `"2"`."""
    first_image: NotRequired[str]
    """The first frame image. An https URL or a data URL."""
    last_image: NotRequired[str]
    """The last frame image. An https URL or a data URL."""
    image: NotRequired[str]
    """The reference image. An https URL or a data URL."""
    additional_images: NotRequired[list[str]]
    """Additional reference images. Each an https URL or a data URL."""
    videos: NotRequired[list[str]]
    """The source videos. Each an https URL or a data URL."""
    audio: NotRequired[bool]
    """Default: `true`."""
    use_character_voices: NotRequired[bool]
    """Default: `true`."""


class LemonConfig(TypedDict):
    """A partial config for Lemon. Sent to `POST /v1/lemon/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["lemon", "lemon-2"]]
    """The model variant to generate with. Default: `"lemon"`."""
    aspect_ratio: NotRequired[Literal["21:9", "16:9", "4:3", "1:1", "3:4", "9:16"]]
    """Aspect ratio as `W:H`. Default: `"16:9"`."""
    resolution: NotRequired[Literal["480p", "720p", "1080p", "4k"]]
    """Output resolution token. Default: `"480p"`."""
    duration: NotRequired[Literal["2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "31", "32", "33", "34", "35", "36", "37", "38", "39", "40", "41", "42", "43", "44", "45"]]
    """Clip length in seconds, as a token. Default: `"3"`."""
    first_image: NotRequired[str]
    """The first frame image. An https URL or a data URL."""
    last_image: NotRequired[str]
    """The last frame image. An https URL or a data URL."""
    image: NotRequired[str]
    """The reference image. An https URL or a data URL."""
    additional_images: NotRequired[list[str]]
    """Additional reference images. Each an https URL or a data URL."""
    videos: NotRequired[list[str]]
    """The source videos. Each an https URL or a data URL."""
    audio: NotRequired[bool]
    """Default: `true`."""
    prompt_extend: NotRequired[bool]
    """Default: `false`."""
    use_character_voices: NotRequired[bool]
    """Default: `true`."""


class LtxVideoConfig(TypedDict):
    """A partial config for LTX Video. Sent to `POST /v1/ltx_video/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["ltx-video-096-distilled", "ltx-video-096-dev"]]
    """The model variant to generate with. Default: `"ltx-video-096-distilled"`."""
    aspect_ratio: NotRequired[Literal["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"]]
    """Aspect ratio as `W:H`. Default: `"3:2"`."""
    resolution: NotRequired[Literal["240p", "360p", "480p", "720p"]]
    """Output resolution token. Default: `"480p"`."""
    first_image: NotRequired[str]
    """The first frame image. An https URL or a data URL."""
    negative_prompt: NotRequired[str]
    """Default: `"worst quality, inconsistent motion, blurry, jittery, distorted"`."""
    num_inference_steps: NotRequired[float]
    """Default: `8`."""
    guidance_scale: NotRequired[float]
    """Default: `3`."""
    decode_timestep: NotRequired[float]
    """Default: `0.05`."""
    decode_noise_scale: NotRequired[float]
    """Default: `0.025`."""
    prompt_enhance: NotRequired[bool]
    """Default: `true`."""


class MagejutsuConfig(TypedDict):
    """A partial config for Magejutsu. Sent to `POST /v1/magejutsu/generate`."""
    prompt: NotRequired[str]
    """Optional directions; leave out to let the model decide. Default: `""`."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["magejutsu", "magejutsu-lite", "magejutsu-feather"]]
    """The model variant to generate with. Default: `"magejutsu"`."""
    resolution: NotRequired[Literal["480p", "720p", "1080p", "4k"]]
    """Output resolution token. Default: `"720p"`."""
    mode: NotRequired[Literal["motion_transfer", "object_swap"]]
    """One of the listed tokens. Default: `"motion_transfer"`."""
    image: NotRequired[str]
    """The reference image. An https URL or a data URL."""
    additional_images: NotRequired[list[str]]
    """Additional reference images. Each an https URL or a data URL."""
    videos: NotRequired[list[str]]
    """The source videos. Each an https URL or a data URL."""
    draft: NotRequired[bool]
    """Make a draft: a 480p take that can be finished later, as the same take, at 1080p or 4k. Only on magejutsu at 480p; ignored otherwise."""
    draft_source_id: NotRequired[str]
    """Finish a draft: the request id of one of your drafts, sent with the draft's own config and the `resolution` to finish it at (1080p or 4k)."""
    keep_original_audio: NotRequired[bool]
    """Default: `true`."""


class MagiConfig(TypedDict):
    """A partial config for Magi 2.0. Sent to `POST /v1/magi/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["magi-2.0"]]
    """The model variant to generate with. Default: `"magi-2.0"`."""
    aspect_ratio: NotRequired[Literal["21:9", "16:9", "4:3", "1:1", "3:4", "9:16"]]
    """Aspect ratio as `W:H`. Default: `"16:9"`."""
    resolution: NotRequired[Literal["1080p"]]
    """Output resolution token. Default: `"1080p"`."""
    duration: NotRequired[Literal["4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30"]]
    """Clip length in seconds, as a token. Default: `"4"`."""
    image: NotRequired[str]
    """The reference image. An https URL or a data URL."""
    additional_images: NotRequired[list[str]]
    """Additional reference images. Each an https URL or a data URL."""
    videos: NotRequired[list[str]]
    """The source videos. Each an https URL or a data URL."""
    use_character_voices: NotRequired[bool]
    """Default: `true`."""


class MelonConfig(TypedDict):
    """A partial config for Melon. Sent to `POST /v1/melon/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["melon", "melon-pro"]]
    """The model variant to generate with. Default: `"melon"`."""
    aspect_ratio: NotRequired[Literal["16:9", "9:16", "1:1", "3:4", "4:3"]]
    """Aspect ratio as `W:H`. Default: `"16:9"`."""
    resolution: NotRequired[Literal["540p", "720p", "1080p"]]
    """Output resolution token. Default: `"540p"`."""
    duration: NotRequired[Literal["3", "4", "5", "6", "8", "10", "16"]]
    """Clip length in seconds, as a token. Default: `"4"`."""
    first_image: NotRequired[str]
    """The first frame image. An https URL or a data URL."""
    last_image: NotRequired[str]
    """The last frame image. An https URL or a data URL."""
    image: NotRequired[str]
    """The reference image. An https URL or a data URL."""
    additional_images: NotRequired[list[str]]
    """Additional reference images. Each an https URL or a data URL."""
    generate_audio: NotRequired[bool]
    """Default: `false`."""


class MinimaxH3Config(TypedDict):
    """A partial config for MiniMax-H3. Sent to `POST /v1/minimax_h3/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["minimax-h3-turbo", "pika-h3-flex", "minimax-h3"]]
    """The model variant to generate with. Default: `"pika-h3-flex"`."""
    aspect_ratio: NotRequired[Literal["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"]]
    """Aspect ratio as `W:H`. Default: `"16:9"`."""
    resolution: NotRequired[Literal["480p", "544p", "720p", "768p"]]
    """Output resolution token. Default: `"480p"`."""
    duration: NotRequired[Literal["5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15"]]
    """Clip length in seconds, as a token. Default: `"5"`."""
    first_image: NotRequired[str]
    """The first frame image. An https URL or a data URL."""
    last_image: NotRequired[str]
    """The last frame image. An https URL or a data URL."""
    image: NotRequired[str]
    """The reference image. An https URL or a data URL."""
    additional_images: NotRequired[list[str]]
    """Additional reference images. Each an https URL or a data URL."""
    videos: NotRequired[list[str]]
    """The source videos. Each an https URL or a data URL."""
    use_character_voices: NotRequired[bool]
    """Default: `true`."""


class MuseVideoConfig(TypedDict):
    """A partial config for Muse Video 2.0. Sent to `POST /v1/muse_video/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["muse-video-2.0"]]
    """The model variant to generate with. Default: `"muse-video-2.0"`."""
    aspect_ratio: NotRequired[Literal["21:9", "16:9", "4:3", "1:1", "3:4", "9:16"]]
    """Aspect ratio as `W:H`. Default: `"16:9"`."""
    resolution: NotRequired[Literal["720p"]]
    """Output resolution token. Default: `"720p"`."""
    duration: NotRequired[Literal["4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30"]]
    """Clip length in seconds, as a token. Default: `"4"`."""
    image: NotRequired[str]
    """The reference image. An https URL or a data URL."""
    additional_images: NotRequired[list[str]]
    """Additional reference images. Each an https URL or a data URL."""
    videos: NotRequired[list[str]]
    """The source videos. Each an https URL or a data URL."""
    continue_video: NotRequired[bool]
    """Default: `false`."""
    use_character_voices: NotRequired[bool]
    """Default: `true`."""


class PixverseVideoConfig(TypedDict):
    """A partial config for PixVerse 7.0. Sent to `POST /v1/pixverse_video/generate`."""
    prompt: NotRequired[str]
    """Optional directions; leave out to let the model decide. Default: `""`."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["pixverse-7.0"]]
    """The model variant to generate with. Default: `"pixverse-7.0"`."""
    aspect_ratio: NotRequired[Literal["21:9", "16:9", "3:2", "4:3", "1:1", "3:4", "2:3", "9:16"]]
    """Aspect ratio as `W:H`. Default: `"16:9"`."""
    resolution: NotRequired[Literal["480p", "720p", "1080p", "2k"]]
    """Output resolution token. Default: `"480p"`."""
    duration: NotRequired[Literal["3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "31", "32", "33", "34", "35", "36", "37", "38", "39", "40", "41", "42", "43", "44", "45", "46", "47", "48", "49", "50", "51", "52", "53", "54", "55", "56", "57", "58", "59", "60"]]
    """Clip length in seconds, as a token. Default: `"3"`."""
    first_image: NotRequired[str]
    """The first frame image. An https URL or a data URL."""
    image: NotRequired[str]
    """The reference image. An https URL or a data URL."""
    additional_images: NotRequired[list[str]]
    """Additional reference images. Each an https URL or a data URL."""
    videos: NotRequired[list[str]]
    """The source videos. Each an https URL or a data URL."""
    audio: NotRequired[bool]
    """Default: `true`."""
    use_character_voices: NotRequired[bool]
    """Default: `true`."""


class PlumConfig(TypedDict):
    """A partial config for Plum. Sent to `POST /v1/plum/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["plum", "plum-max", "plum-fast"]]
    """The model variant to generate with. Default: `"plum-fast"`."""
    aspect_ratio: NotRequired[Literal["16:9", "9:16", "1:1", "4:3", "3:4", "21:9"]]
    """Aspect ratio as `W:H`. Default: `"16:9"`."""
    resolution: NotRequired[Literal["768P", "2K", "480P"]]
    """Output resolution token. Default: `"480P"`."""
    duration: NotRequired[Literal["4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15"]]
    """Clip length in seconds, as a token. Default: `"5"`."""
    first_image: NotRequired[str]
    """The first frame image. An https URL or a data URL."""
    last_image: NotRequired[str]
    """The last frame image. An https URL or a data URL."""
    image: NotRequired[str]
    """The reference image. An https URL or a data URL."""
    additional_images: NotRequired[list[str]]
    """Additional reference images. Each an https URL or a data URL."""
    videos: NotRequired[list[str]]
    """The source videos. Each an https URL or a data URL."""
    use_character_voices: NotRequired[bool]
    """Default: `true`."""


class SeedanceConfig(TypedDict):
    """A partial config for Seedance. Sent to `POST /v1/seedance/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["seedance-2.0-mini", "seedance-2.0-fast", "seedance-2.0", "seedance-2.5-flash", "seedance-2.5", "seedance-2.6", "seedance-2.6-flash"]]
    """The model variant to generate with. Default: `"seedance-2.5"`."""
    aspect_ratio: NotRequired[Literal["16:9", "9:16", "1:1"]]
    """Aspect ratio as `W:H`. Default: `"16:9"`."""
    resolution: NotRequired[Literal["480p", "720p", "1080p", "4k"]]
    """Output resolution token. Default: `"480p"`."""
    duration: NotRequired[Literal["4", "5", "8", "10", "15", "20", "25", "30"]]
    """Clip length in seconds, as a token. Default: `"4"`."""
    image: NotRequired[str]
    """The reference image. An https URL or a data URL."""
    additional_images: NotRequired[list[str]]
    """Additional reference images. Each an https URL or a data URL."""
    videos: NotRequired[list[str]]
    """The source videos. Each an https URL or a data URL."""
    draft: NotRequired[bool]
    """Make a draft: a 480p take that can be finished later, as the same take, at 1080p or 4k. Only on seedance-2.5 at 480p; ignored otherwise."""
    draft_source_id: NotRequired[str]
    """Finish a draft: the request id of one of your drafts, sent with the draft's own config and the `resolution` to finish it at (1080p or 4k)."""
    use_character_voices: NotRequired[bool]
    """Default: `true`."""


class Wan3Config(TypedDict):
    """A partial config for Wan 3.0. Sent to `POST /v1/wan_3/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["wan-3.0"]]
    """The model variant to generate with. Default: `"wan-3.0"`."""
    aspect_ratio: NotRequired[Literal["16:9", "4:3", "1:1", "3:4", "9:16"]]
    """Aspect ratio as `W:H`. Default: `"16:9"`."""
    resolution: NotRequired[Literal["480p", "720p", "1080p"]]
    """Output resolution token. Default: `"480p"`."""
    duration: NotRequired[Literal["2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30"]]
    """Clip length in seconds, as a token. Default: `"3"`."""
    first_image: NotRequired[str]
    """The first frame image. An https URL or a data URL."""
    last_image: NotRequired[str]
    """The last frame image. An https URL or a data URL."""
    image: NotRequired[str]
    """The reference image. An https URL or a data URL."""
    additional_images: NotRequired[list[str]]
    """Additional reference images. Each an https URL or a data URL."""
    videos: NotRequired[list[str]]
    """The source videos. Each an https URL or a data URL."""
    audio: NotRequired[bool]
    """Default: `true`."""
    prompt_extend: NotRequired[bool]
    """Default: `false`."""
    use_character_voices: NotRequired[bool]
    """Default: `true`."""


class Wan22Config(TypedDict):
    """A partial config for Wan Video v2.2. Sent to `POST /v1/wan_22/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["wan22-video", "wan22-video-lightning"]]
    """The model variant to generate with. Default: `"wan22-video"`."""
    aspect_ratio: NotRequired[Literal["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"]]
    """Aspect ratio as `W:H`. Default: `"16:9"`."""
    resolution: NotRequired[Literal["240p", "360p", "480p", "720p"]]
    """Output resolution token. Default: `"240p"`."""
    first_image: NotRequired[str]
    """The first frame image. An https URL or a data URL."""
    negative_prompt: NotRequired[str]
    """Default: `""`."""
    num_inference_steps: NotRequired[float]
    """Default: `15`."""
    guidance_scale: NotRequired[float]
    """Default: `4`."""
    flow_shift: NotRequired[float]
    """Default: `12`."""
    num_frames: NotRequired[float]
    """Default: `81`."""


class ElevenMusicConfig(TypedDict):
    """A partial config for Eleven Music. Sent to `POST /v1/eleven_music/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["eleven-music-v2.5"]]
    """The model variant to generate with. Default: `"eleven-music-v2.5"`."""
    duration: NotRequired[Literal["10", "30", "60", "120", "180", "300"]]
    """Clip length in seconds, as a token. Default: `"30"`."""
    instrumental: NotRequired[bool]
    """Default: `false`."""


class ElevenSpeechConfig(TypedDict):
    """A partial config for Eleven Speech. Sent to `POST /v1/eleven_speech/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["eleven-v4"]]
    """The model variant to generate with. Default: `"eleven-v4"`."""
    voice: NotRequired[Literal["darian", "talia", "elara", "baxter", "eldrin", "elowen", "kaelen", "lawrence", "alicia", "maisie", "warren", "jade", "caleb", "sawyer", "florence", "wyatt"]]
    """The voice that speaks the prompt. Default: `"darian"`."""
    stability: NotRequired[float]
    """Default: `0.5`."""


class MinimaxMusicConfig(TypedDict):
    """A partial config for MiniMax Music 3. Sent to `POST /v1/minimax_music/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["minimax-music-3"]]
    """The model variant to generate with. Default: `"minimax-music-3"`."""
    duration: NotRequired[Literal["30", "60", "120", "180", "240", "300"]]
    """Clip length in seconds, as a token. Default: `"120"`."""
    lyrics: NotRequired[str]
    """Default: `""`."""
    instrumental: NotRequired[bool]
    """Default: `false`."""


class SeedAudioConfig(TypedDict):
    """A partial config for Seed Audio. Sent to `POST /v1/seed_audio/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["seed-audio-1.5", "seed-audio-1.0"]]
    """The model variant to generate with. Default: `"seed-audio-1.5"`."""
    duration: NotRequired[Literal["5", "10", "30", "60", "90", "120", "180", "240", "300", "360"]]
    """Clip length in seconds, as a token. Default: `"5"`."""
    image: NotRequired[str]
    """The reference image. An https URL or a data URL."""
    video: NotRequired[str]
    """The source video. An https URL or a data URL."""
    sample_rate: NotRequired[float]
    """Default: `48000`."""
    speech_rate: NotRequired[float]
    """Default: `0`."""
    loudness_rate: NotRequired[float]
    """Default: `0`."""
    pitch_rate: NotRequired[float]
    """Default: `0`."""


class SeedTtsConfig(TypedDict):
    """A partial config for Seed TTS. Sent to `POST /v1/seed_tts/generate`."""
    prompt: str
    """The text prompt."""
    seed: NotRequired[int | None]
    """Integer seed for reproducible output; omit or send null for a random seed."""
    model_id: NotRequired[Literal["seed-tts-3.0"]]
    """The model variant to generate with. Default: `"seed-tts-3.0"`."""
    voice: NotRequired[Literal["allison", "margaret", "megan", "daphne", "naomi", "natasha", "charlotte", "harriet", "dean", "nigel", "julian", "orion", "jasper", "rory", "harrison", "barnaby", "callum", "lucia", "renata", "diego", "elodie", "antoine", "stella", "sven", "matteo", "camila", "thiago", "haruka", "hiro", "minji", "jaeho", "xiaohe", "xiaotian", "fatma", "youssef", "aditi", "irina"]]
    """The voice that speaks the prompt. Default: `"allison"`."""
    language: NotRequired[Literal["auto", "af", "am", "ar", "as", "ast", "az", "be", "bg", "bn", "bs", "ca", "ceb", "ckb", "cs", "cy", "da", "de", "el", "en", "en-GB", "es", "es-MX", "et", "fa", "fi", "fil", "fr", "fuv", "gl", "gu", "ha", "he", "hi", "hr", "hu", "hy", "id", "ig", "is", "it", "ja", "jv", "ka", "kam", "kea", "kk", "km", "kn", "ko", "ky", "lb", "lg", "ln", "lo", "lt", "luo", "lv", "mi", "mk", "ml", "mn", "mr", "ms", "mt", "my", "ne", "nl", "no", "nso", "ny", "oc", "ory", "pa", "pl", "ps", "pt", "pt-BR", "ro", "ru", "sd", "sk", "sl", "sn", "sq", "sr", "sv", "sw", "ta", "te", "tg", "th", "tr", "uk", "umb", "ur", "uz", "vi", "wo", "xh", "yo", "yue", "zh", "zh-CN-x-beijing", "zh-CN-x-changsha", "zh-CN-x-dongbei", "zh-CN-x-henan", "zh-CN-x-hubei", "zh-CN-x-kejia", "zh-CN-x-minnan", "zh-CN-x-nanchang", "zh-CN-x-nanjing", "zh-CN-x-shaanxi", "zh-CN-x-shandong", "zh-CN-x-shanghai", "zh-CN-x-sichuan", "zh-CN-x-taiwan", "zh-CN-x-tangshan", "zh-CN-x-tianjin", "zu"]]
    """One of the listed tokens. Default: `"auto"`."""
    speed: NotRequired[float]
    """Default: `1`."""
    pitch: NotRequired[float]
    """Default: `0`."""


class ArchitectureInfo(TypedDict):
    """An architecture's name, output type, and request-body JSON Schema."""
    name: str
    type: Literal["image", "video", "audio"]
    schema: dict[str, Any]


ARCHITECTURES: dict[str, ArchitectureInfo] = {
    "anima": {
        "name": "Anima",
        "type": "image",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["anima-v1"],
                    "description": "The model variant to generate with.",
                    "default": "anima-v1",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "4:5",
                },
                "resolution": {
                    "type": "string",
                    "enum": ["1k", "2k"],
                    "description": "Output resolution token.",
                    "default": "1k",
                },
                "scheduler": {
                    "type": "string",
                    "default": "euler",
                },
                "shift": {
                    "type": "number",
                    "default": 3,
                },
                "prompt_weighting": {
                    "type": "boolean",
                    "default": True,
                },
                "num_inference_steps": {
                    "type": "number",
                    "default": 30,
                },
                "guidance_scale": {
                    "type": "number",
                    "default": 5,
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "chroma": {
        "name": "Chroma",
        "type": "image",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["chroma-v1-hd"],
                    "description": "The model variant to generate with.",
                    "default": "chroma-v1-hd",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "4:5",
                },
                "num_inference_steps": {
                    "type": "number",
                    "default": 40,
                },
                "guidance_scale": {
                    "type": "number",
                    "default": 3,
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "flux2": {
        "name": "Flux 2",
        "type": "image",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["flux2-dev"],
                    "description": "The model variant to generate with.",
                    "default": "flux2-dev",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "4:5",
                },
                "resolution": {
                    "type": "string",
                    "enum": ["1k", "2k"],
                    "description": "Output resolution token.",
                    "default": "1k",
                },
                "image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The reference image. An https URL or a data URL.",
                },
                "additional_images": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "Additional reference images. Each an https URL or a data URL.",
                },
                "num_inference_steps": {
                    "type": "number",
                    "default": 28,
                },
                "guidance_scale": {
                    "type": "number",
                    "default": 4,
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "gpt_image_2": {
        "name": "GPT Image 2",
        "type": "image",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["gpt-image-2", "gpt-image-2.5-flare", "gpt-image-2.5-sunburst", "gpt-image-2.6-flare", "gpt-image-2.6-sunburst"],
                    "description": "The model variant to generate with.",
                    "default": "gpt-image-2",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "4:5",
                },
                "resolution": {
                    "type": "string",
                    "enum": ["1K", "2K"],
                    "description": "Output resolution token.",
                    "default": "1K",
                },
                "output_format": {
                    "type": "string",
                    "enum": ["jpeg", "gif"],
                    "description": "The file to make: `jpeg` for a still, or `gif` for an animation on a GPT Image 2.6 model.",
                    "default": "jpeg",
                },
                "image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The reference image. An https URL or a data URL.",
                },
                "additional_images": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "Additional reference images. Each an https URL or a data URL.",
                },
                "quality": {
                    "type": "string",
                    "default": "low",
                },
                "frame_count": {
                    "type": "number",
                    "default": 9,
                },
                "frame_duration_ms": {
                    "type": "number",
                    "default": 200,
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "grok_image": {
        "name": "Grok Image",
        "type": "image",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["grok-imagine-image", "grok-imagine-image-2.0"],
                    "description": "The model variant to generate with.",
                    "default": "grok-imagine-image-2.0",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["1:1", "16:9", "9:16", "4:3", "3:4", "3:2", "2:3", "2:1", "1:2", "19.5:9", "9:19.5", "20:9", "9:20"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "1:1",
                },
                "resolution": {
                    "type": "string",
                    "enum": ["1k", "2k"],
                    "description": "Output resolution token.",
                    "default": "1k",
                },
                "image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The reference image. An https URL or a data URL.",
                },
                "additional_images": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "Additional reference images. Each an https URL or a data URL.",
                },
                "quality": {
                    "type": "string",
                    "default": "medium",
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "guava": {
        "name": "Guava",
        "type": "image",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["guava", "guava-pro", "guava-pro-v1-5", "guava-2", "guava-2-pro"],
                    "description": "The model variant to generate with.",
                    "default": "guava",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "4:5",
                },
                "resolution": {
                    "type": "string",
                    "enum": ["1K", "2K"],
                    "description": "Output resolution token.",
                    "default": "1K",
                },
                "image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The reference image. An https URL or a data URL.",
                },
                "additional_images": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "Additional reference images. Each an https URL or a data URL.",
                },
                "prompt_extend": {
                    "type": "boolean",
                    "default": False,
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "hidream": {
        "name": "HiDream",
        "type": "image",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["hidream-fast"],
                    "description": "The model variant to generate with.",
                    "default": "hidream-fast",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "4:5",
                },
                "negative_prompt": {
                    "type": "string",
                    "default": "",
                },
                "num_inference_steps": {
                    "type": "number",
                    "default": 16,
                },
                "guidance_scale": {
                    "type": "number",
                    "default": 0,
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "krea_2": {
        "name": "Krea 2",
        "type": "image",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["krea-2-turbo"],
                    "description": "The model variant to generate with.",
                    "default": "krea-2-turbo",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "4:5",
                },
                "resolution": {
                    "type": "string",
                    "enum": ["1k", "2k"],
                    "description": "Output resolution token.",
                    "default": "1k",
                },
                "scheduler": {
                    "type": "string",
                    "default": "euler",
                },
                "num_inference_steps": {
                    "type": "number",
                    "default": 8,
                },
                "guidance_scale": {
                    "type": "number",
                    "default": 0,
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "mango": {
        "name": "Mango",
        "type": "image",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["mango", "mango-v2", "mango-v3s", "mango-v3", "mango-v3-turbo", "mango-v4"],
                    "description": "The model variant to generate with.",
                    "default": "mango-v4",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "4:5",
                },
                "resolution": {
                    "type": "string",
                    "enum": ["1K", "2K", "3K", "4K"],
                    "description": "Output resolution token.",
                    "default": "2K",
                },
                "image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The reference image. An https URL or a data URL.",
                },
                "additional_images": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "Additional reference images. Each an https URL or a data URL.",
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "minimax_h3_image": {
        "name": "MiniMax H3 Image",
        "type": "image",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["minimax-h3-image"],
                    "description": "The model variant to generate with.",
                    "default": "minimax-h3-image",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "4:5",
                },
                "resolution": {
                    "type": "string",
                    "enum": ["2k", "4k"],
                    "description": "Output resolution token.",
                    "default": "2k",
                },
                "image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The reference image. An https URL or a data URL.",
                },
                "additional_images": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "Additional reference images. Each an https URL or a data URL.",
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "moss_image": {
        "name": "MOSS-Image",
        "type": "image",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["moss-image"],
                    "description": "The model variant to generate with.",
                    "default": "moss-image",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "4:5",
                },
                "resolution": {
                    "type": "string",
                    "enum": ["1k", "2k"],
                    "description": "Output resolution token.",
                    "default": "1k",
                },
                "num_inference_steps": {
                    "type": "number",
                    "default": 50,
                },
                "guidance_scale": {
                    "type": "number",
                    "default": 3,
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "nano_banana_v2": {
        "name": "Nano Banana 2",
        "type": "image",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["nano-banana-v3", "nano-banana-v2.1", "nano-banana-v2"],
                    "description": "The model variant to generate with.",
                    "default": "nano-banana-v3",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["1:1", "1:4", "1:8", "3:2", "2:3", "3:4", "4:1", "4:3", "4:5", "5:4", "8:1", "9:16", "16:9", "21:9"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "1:1",
                },
                "resolution": {
                    "type": "string",
                    "enum": ["512", "1K", "2K", "4K", "8K"],
                    "description": "Output resolution token.",
                    "default": "1K",
                },
                "thinking_level": {
                    "type": "string",
                    "enum": ["minimal", "medium", "high"],
                    "description": "One of the listed tokens.",
                    "default": "minimal",
                },
                "background": {
                    "type": "string",
                    "enum": ["auto", "transparent", "opaque"],
                    "description": "One of the listed tokens.",
                    "default": "auto",
                },
                "image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The reference image. An https URL or a data URL.",
                },
                "additional_images": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "Additional reference images. Each an https URL or a data URL.",
                },
                "web_search": {
                    "type": "boolean",
                    "default": False,
                },
                "image_search": {
                    "type": "boolean",
                    "default": False,
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "photoshoot": {
        "name": "Photoshoot",
        "type": "image",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "maxLength": 20000,
                    "description": "Optional directions; leave out to let the model decide.",
                    "default": "",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["photoshoot", "photoshoot-ultra", "photoshoot-plus", "photoshoot-lite"],
                    "description": "The model variant to generate with.",
                    "default": "photoshoot",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["4:5", "1:1", "9:16", "2:3", "3:2", "16:9"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "4:5",
                },
                "resolution": {
                    "type": "string",
                    "enum": ["2K", "4K"],
                    "description": "Output resolution token.",
                    "default": "2K",
                },
                "vibe": {
                    "type": "string",
                    "enum": ["automatic", "custom", "auraFarming", "nightOutFlash", "oldMoney", "digicam", "mirrorSelfie", "goldenHour", "gymAesthetic", "bedAnywhere", "underwaterDream", "profilePics", "fairyTale", "sciFi", "autumnWalk", "moviePosters", "fantasyEpic", "lakeHouse", "anime", "aroundTheWorld", "magazineCovers", "yacht", "storeListing", "holidayCard", "socialFeed", "cherryBlossom", "stormySea", "editorial", "iceland", "snowDay", "poolside", "moods", "eighties", "tropical", "giantAndTiny", "forest", "stickerPack", "everyArtStyle", "filmStill", "alternateLives", "blackAndWhite", "perfumeAd", "flowerField", "tokyoNight", "desertRoadTrip", "adCampaign", "desertDunes", "slowMorning", "blackTie", "countryside", "kyotoGarden", "rainyWindow", "santorini", "renaissance", "westernFilm", "moonlight", "vacationAlbum", "hotelLobby", "alpineCabin", "privateJet", "parisMorning", "decades", "blueHour", "marrakech", "londonFog", "lisbon", "farmersMarket", "rooftopSunset", "skiTrip", "albumCovers"],
                    "description": "One of the listed tokens.",
                    "default": "automatic",
                },
                "gender": {
                    "type": "string",
                    "enum": ["auto", "woman", "man", "none"],
                    "description": "One of the listed tokens.",
                    "default": "auto",
                },
                "outfit": {
                    "type": "string",
                    "enum": ["original", "restyle", "own"],
                    "description": "One of the listed tokens.",
                    "default": "original",
                },
                "image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The reference image. An https URL or a data URL.",
                    "default": "",
                },
                "additional_images": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "Additional reference images. Each an https URL or a data URL.",
                },
                "companion_images": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "Photos of a second person or pet in every photo. Each an https URL or a data URL.",
                },
                "look_images": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "Photos a `custom` vibe takes its look from. Each an https URL or a data URL.",
                },
                "count": {
                    "type": "number",
                    "default": 8,
                },
            },
            "additionalProperties": True,
            "required": [],
        },
    },
    "sdxl_plus": {
        "name": "SDXL Plus",
        "type": "image",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "minLength": 1,
                    "description": "The id of any SDXL Plus base model in Mage's model library: a public one, or one this account imported. A model its creator set up runs with that setup (its settings, prompt style, and negative prompt) wherever the request sets none, unless `use_recommended` is false.",
                    "default": "6A35A7855770AE9820A3C931D4964C3817B6D9E3C6F9C4DABB5B3A94E5643B80",
                },
                "use_recommended": {
                    "type": "boolean",
                    "description": "Whether a model its creator set up runs with that setup (its settings, prompt style, and negative prompt) wherever the request sets none (the default), or exactly as sent.",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "4:5",
                },
                "image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The reference image. An https URL or a data URL.",
                },
                "negative_prompt": {
                    "type": "string",
                    "default": "",
                },
                "num_inference_steps": {
                    "type": "number",
                    "default": 50,
                },
                "guidance_scale": {
                    "type": "number",
                    "default": 5,
                },
                "scheduler": {
                    "type": "string",
                    "default": "euler",
                },
                "prompt_embed_version": {
                    "type": "string",
                    "default": "v1",
                },
                "hires": {
                    "type": "boolean",
                    "default": True,
                },
                "hires_strength": {
                    "type": "number",
                    "default": 0.5,
                },
                "adetailer_face": {
                    "type": "boolean",
                    "default": True,
                },
                "adetailer_face_strength": {
                    "type": "number",
                    "default": 0.4,
                },
                "adetailer_face_blur": {
                    "type": "number",
                    "default": 4,
                },
                "adetailer_face_dilation": {
                    "type": "number",
                    "default": 4,
                },
                "adetailer_hands": {
                    "type": "boolean",
                    "default": True,
                },
                "adetailer_hands_strength": {
                    "type": "number",
                    "default": 0.4,
                },
                "adetailer_hands_blur": {
                    "type": "number",
                    "default": 4,
                },
                "adetailer_hands_dilation": {
                    "type": "number",
                    "default": 4,
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "seedream": {
        "name": "Seedream",
        "type": "image",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["seedream-4.0", "seedream-4.5", "seedream-5.0-lite", "seedream-5.0-pro", "seedream-5.0-flash", "seedream-5.5"],
                    "description": "The model variant to generate with.",
                    "default": "seedream-5.5",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "4:5",
                },
                "resolution": {
                    "type": "string",
                    "enum": ["1K", "2K", "3K", "4K"],
                    "description": "Output resolution token.",
                    "default": "2K",
                },
                "image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The reference image. An https URL or a data URL.",
                },
                "additional_images": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "Additional reference images. Each an https URL or a data URL.",
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "shots": {
        "name": "Shots",
        "type": "image",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "maxLength": 20000,
                    "description": "Optional directions; leave out to let the model decide.",
                    "default": "",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["shots", "shots-ultra", "shots-plus"],
                    "description": "The model variant to generate with.",
                    "default": "shots",
                },
                "angles": {
                    "minItems": 2,
                    "maxItems": 11,
                    "type": "array",
                    "items": {
                        "type": "string",
                        "enum": ["front", "front-left", "left", "rear-left", "rear", "rear-right", "right", "front-right", "overhead", "macro", "low"],
                    },
                    "uniqueItems": True,
                    "description": "The camera angles to photograph, each once. Left and right are the camera's as it faces the subject's front, so `left` shows a person's right side.",
                    "default": ["front", "left", "rear", "right"],
                },
                "image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The reference image. An https URL or a data URL.",
                    "default": "",
                },
                "reverse": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "A photo of the back, for the rear angles. An https URL or a data URL.",
                },
            },
            "additionalProperties": True,
            "required": [],
        },
    },
    "stable_diffusion_v15": {
        "name": "Stable Diffusion v1.5",
        "type": "image",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "minLength": 1,
                    "description": "The id of any Stable Diffusion v1.5 base model in Mage's model library: a public one, or one this account imported. A model its creator set up runs with that setup (its settings, prompt style, and negative prompt) wherever the request sets none, unless `use_recommended` is false.",
                    "default": "15012C538F503CE2EBFC2C8547B268C75CCDAFF7A281DB55399940FF1D70E21D",
                },
                "use_recommended": {
                    "type": "boolean",
                    "description": "Whether a model its creator set up runs with that setup (its settings, prompt style, and negative prompt) wherever the request sets none (the default), or exactly as sent.",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "4:5",
                },
                "image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The reference image. An https URL or a data URL.",
                },
                "negative_prompt": {
                    "type": "string",
                    "default": "",
                },
                "num_inference_steps": {
                    "type": "number",
                    "default": 20,
                },
                "guidance_scale": {
                    "type": "number",
                    "default": 7.5,
                },
                "scheduler": {
                    "type": "string",
                    "default": "kdpm2_karras",
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "stable_diffusion_v35_large": {
        "name": "Stable Diffusion v3.5 Large",
        "type": "image",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["sd-3-5-large"],
                    "description": "The model variant to generate with.",
                    "default": "sd-3-5-large",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "4:5",
                },
                "image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The reference image. An https URL or a data URL.",
                },
                "negative_prompt": {
                    "type": "string",
                    "default": "",
                },
                "num_inference_steps": {
                    "type": "number",
                    "default": 28,
                },
                "guidance_scale": {
                    "type": "number",
                    "default": 7.5,
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "stable_diffusion_xl": {
        "name": "Stable Diffusion XL",
        "type": "image",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "minLength": 1,
                    "description": "The id of any Stable Diffusion XL base model in Mage's model library: a public one, or one this account imported. A model its creator set up runs with that setup (its settings, prompt style, and negative prompt) wherever the request sets none, unless `use_recommended` is false.",
                    "default": "6A35A7855770AE9820A3C931D4964C3817B6D9E3C6F9C4DABB5B3A94E5643B80",
                },
                "use_recommended": {
                    "type": "boolean",
                    "description": "Whether a model its creator set up runs with that setup (its settings, prompt style, and negative prompt) wherever the request sets none (the default), or exactly as sent.",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "4:5",
                },
                "image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The reference image. An https URL or a data URL.",
                },
                "negative_prompt": {
                    "type": "string",
                    "default": "",
                },
                "num_inference_steps": {
                    "type": "number",
                    "default": 30,
                },
                "guidance_scale": {
                    "type": "number",
                    "default": 7,
                },
                "prompt_embed_version": {
                    "type": "string",
                    "default": "v1",
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "z_image": {
        "name": "Z-Image",
        "type": "image",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["z-image-turbo"],
                    "description": "The model variant to generate with.",
                    "default": "z-image-turbo",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "4:5",
                },
                "resolution": {
                    "type": "string",
                    "enum": ["1k", "2k"],
                    "description": "Output resolution token.",
                    "default": "1k",
                },
                "num_inference_steps": {
                    "type": "number",
                    "default": 9,
                },
                "guidance_scale": {
                    "type": "number",
                    "default": 0,
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "cherry": {
        "name": "Cherry",
        "type": "video",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["cherry-mini", "cherry", "cherry-pro", "cherry-2", "cherry-2-pro"],
                    "description": "The model variant to generate with.",
                    "default": "cherry-2-pro",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["16:9", "9:16", "1:1"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "16:9",
                },
                "resolution": {
                    "type": "string",
                    "enum": ["480p", "720p", "1080p", "4k"],
                    "description": "Output resolution token.",
                    "default": "480p",
                },
                "duration": {
                    "type": "string",
                    "enum": ["4", "5", "8", "10", "15", "20", "25", "30"],
                    "description": "Clip length in seconds, as a token.",
                    "default": "4",
                },
                "image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The reference image. An https URL or a data URL.",
                },
                "additional_images": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "Additional reference images. Each an https URL or a data URL.",
                },
                "videos": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "The source videos. Each an https URL or a data URL.",
                },
                "draft": {
                    "type": "boolean",
                    "description": "Make a draft: a 480p take that can be finished later, as the same take, at 1080p or 4k. Only on cherry-2-pro at 480p; ignored otherwise.",
                },
                "draft_source_id": {
                    "type": "string",
                    "description": "Finish a draft: the request id of one of your drafts, sent with the draft's own config and the `resolution` to finish it at (1080p or 4k).",
                },
                "use_character_voices": {
                    "type": "boolean",
                    "default": True,
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "grok_video": {
        "name": "Grok Video",
        "type": "video",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["grok-imagine-video"],
                    "description": "The model variant to generate with.",
                    "default": "grok-imagine-video",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["1:1", "16:9", "9:16", "4:3", "3:4", "3:2", "2:3"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "16:9",
                },
                "resolution": {
                    "type": "string",
                    "enum": ["480p", "720p"],
                    "description": "Output resolution token.",
                    "default": "480p",
                },
                "duration": {
                    "type": "string",
                    "enum": ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15"],
                    "description": "Clip length in seconds, as a token.",
                    "default": "5",
                },
                "image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The reference image. An https URL or a data URL.",
                },
                "additional_images": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "Additional reference images. Each an https URL or a data URL.",
                },
                "video": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The source video. An https URL or a data URL.",
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "happywan": {
        "name": "HappyWan",
        "type": "video",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["happywan"],
                    "description": "The model variant to generate with.",
                    "default": "happywan",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["21:9", "16:9", "4:3", "1:1", "3:4", "9:16"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "16:9",
                },
                "resolution": {
                    "type": "string",
                    "enum": ["480p", "720p", "1080p", "4k"],
                    "description": "Output resolution token.",
                    "default": "480p",
                },
                "duration": {
                    "type": "string",
                    "enum": ["2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "31", "32", "33", "34", "35", "36", "37", "38", "39", "40", "41", "42", "43", "44", "45"],
                    "description": "Clip length in seconds, as a token.",
                    "default": "2",
                },
                "first_image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The first frame image. An https URL or a data URL.",
                },
                "last_image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The last frame image. An https URL or a data URL.",
                },
                "image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The reference image. An https URL or a data URL.",
                },
                "additional_images": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "Additional reference images. Each an https URL or a data URL.",
                },
                "videos": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "The source videos. Each an https URL or a data URL.",
                },
                "audio": {
                    "type": "boolean",
                    "default": True,
                },
                "use_character_voices": {
                    "type": "boolean",
                    "default": True,
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "lemon": {
        "name": "Lemon",
        "type": "video",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["lemon", "lemon-2"],
                    "description": "The model variant to generate with.",
                    "default": "lemon",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["21:9", "16:9", "4:3", "1:1", "3:4", "9:16"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "16:9",
                },
                "resolution": {
                    "type": "string",
                    "enum": ["480p", "720p", "1080p", "4k"],
                    "description": "Output resolution token.",
                    "default": "480p",
                },
                "duration": {
                    "type": "string",
                    "enum": ["2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "31", "32", "33", "34", "35", "36", "37", "38", "39", "40", "41", "42", "43", "44", "45"],
                    "description": "Clip length in seconds, as a token.",
                    "default": "3",
                },
                "first_image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The first frame image. An https URL or a data URL.",
                },
                "last_image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The last frame image. An https URL or a data URL.",
                },
                "image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The reference image. An https URL or a data URL.",
                },
                "additional_images": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "Additional reference images. Each an https URL or a data URL.",
                },
                "videos": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "The source videos. Each an https URL or a data URL.",
                },
                "audio": {
                    "type": "boolean",
                    "default": True,
                },
                "prompt_extend": {
                    "type": "boolean",
                    "default": False,
                },
                "use_character_voices": {
                    "type": "boolean",
                    "default": True,
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "ltx_video": {
        "name": "LTX Video",
        "type": "video",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["ltx-video-096-distilled", "ltx-video-096-dev"],
                    "description": "The model variant to generate with.",
                    "default": "ltx-video-096-distilled",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "3:2",
                },
                "resolution": {
                    "type": "string",
                    "enum": ["240p", "360p", "480p", "720p"],
                    "description": "Output resolution token.",
                    "default": "480p",
                },
                "first_image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The first frame image. An https URL or a data URL.",
                },
                "negative_prompt": {
                    "type": "string",
                    "default": "worst quality, inconsistent motion, blurry, jittery, distorted",
                },
                "num_inference_steps": {
                    "type": "number",
                    "default": 8,
                },
                "guidance_scale": {
                    "type": "number",
                    "default": 3,
                },
                "decode_timestep": {
                    "type": "number",
                    "default": 0.05,
                },
                "decode_noise_scale": {
                    "type": "number",
                    "default": 0.025,
                },
                "prompt_enhance": {
                    "type": "boolean",
                    "default": True,
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "magejutsu": {
        "name": "Magejutsu",
        "type": "video",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "maxLength": 20000,
                    "description": "Optional directions; leave out to let the model decide.",
                    "default": "",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["magejutsu", "magejutsu-lite", "magejutsu-feather"],
                    "description": "The model variant to generate with.",
                    "default": "magejutsu",
                },
                "resolution": {
                    "type": "string",
                    "enum": ["480p", "720p", "1080p", "4k"],
                    "description": "Output resolution token.",
                    "default": "720p",
                },
                "mode": {
                    "type": "string",
                    "enum": ["motion_transfer", "object_swap"],
                    "description": "One of the listed tokens.",
                    "default": "motion_transfer",
                },
                "image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The reference image. An https URL or a data URL.",
                },
                "additional_images": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "Additional reference images. Each an https URL or a data URL.",
                },
                "videos": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "The source videos. Each an https URL or a data URL.",
                },
                "draft": {
                    "type": "boolean",
                    "description": "Make a draft: a 480p take that can be finished later, as the same take, at 1080p or 4k. Only on magejutsu at 480p; ignored otherwise.",
                },
                "draft_source_id": {
                    "type": "string",
                    "description": "Finish a draft: the request id of one of your drafts, sent with the draft's own config and the `resolution` to finish it at (1080p or 4k).",
                },
                "keep_original_audio": {
                    "type": "boolean",
                    "default": True,
                },
            },
            "additionalProperties": True,
            "required": [],
        },
    },
    "magi": {
        "name": "Magi 2.0",
        "type": "video",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["magi-2.0"],
                    "description": "The model variant to generate with.",
                    "default": "magi-2.0",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["21:9", "16:9", "4:3", "1:1", "3:4", "9:16"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "16:9",
                },
                "resolution": {
                    "type": "string",
                    "enum": ["1080p"],
                    "description": "Output resolution token.",
                    "default": "1080p",
                },
                "duration": {
                    "type": "string",
                    "enum": ["4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30"],
                    "description": "Clip length in seconds, as a token.",
                    "default": "4",
                },
                "image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The reference image. An https URL or a data URL.",
                },
                "additional_images": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "Additional reference images. Each an https URL or a data URL.",
                },
                "videos": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "The source videos. Each an https URL or a data URL.",
                },
                "use_character_voices": {
                    "type": "boolean",
                    "default": True,
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "melon": {
        "name": "Melon",
        "type": "video",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["melon", "melon-pro"],
                    "description": "The model variant to generate with.",
                    "default": "melon",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["16:9", "9:16", "1:1", "3:4", "4:3"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "16:9",
                },
                "resolution": {
                    "type": "string",
                    "enum": ["540p", "720p", "1080p"],
                    "description": "Output resolution token.",
                    "default": "540p",
                },
                "duration": {
                    "type": "string",
                    "enum": ["3", "4", "5", "6", "8", "10", "16"],
                    "description": "Clip length in seconds, as a token.",
                    "default": "4",
                },
                "first_image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The first frame image. An https URL or a data URL.",
                },
                "last_image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The last frame image. An https URL or a data URL.",
                },
                "image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The reference image. An https URL or a data URL.",
                },
                "additional_images": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "Additional reference images. Each an https URL or a data URL.",
                },
                "generate_audio": {
                    "type": "boolean",
                    "default": False,
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "minimax_h3": {
        "name": "MiniMax-H3",
        "type": "video",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["minimax-h3-turbo", "pika-h3-flex", "minimax-h3"],
                    "description": "The model variant to generate with.",
                    "default": "pika-h3-flex",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "16:9",
                },
                "resolution": {
                    "type": "string",
                    "enum": ["480p", "544p", "720p", "768p"],
                    "description": "Output resolution token.",
                    "default": "480p",
                },
                "duration": {
                    "type": "string",
                    "enum": ["5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15"],
                    "description": "Clip length in seconds, as a token.",
                    "default": "5",
                },
                "first_image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The first frame image. An https URL or a data URL.",
                },
                "last_image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The last frame image. An https URL or a data URL.",
                },
                "image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The reference image. An https URL or a data URL.",
                },
                "additional_images": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "Additional reference images. Each an https URL or a data URL.",
                },
                "videos": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "The source videos. Each an https URL or a data URL.",
                },
                "use_character_voices": {
                    "type": "boolean",
                    "default": True,
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "muse_video": {
        "name": "Muse Video 2.0",
        "type": "video",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["muse-video-2.0"],
                    "description": "The model variant to generate with.",
                    "default": "muse-video-2.0",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["21:9", "16:9", "4:3", "1:1", "3:4", "9:16"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "16:9",
                },
                "resolution": {
                    "type": "string",
                    "enum": ["720p"],
                    "description": "Output resolution token.",
                    "default": "720p",
                },
                "duration": {
                    "type": "string",
                    "enum": ["4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30"],
                    "description": "Clip length in seconds, as a token.",
                    "default": "4",
                },
                "image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The reference image. An https URL or a data URL.",
                },
                "additional_images": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "Additional reference images. Each an https URL or a data URL.",
                },
                "videos": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "The source videos. Each an https URL or a data URL.",
                },
                "continue_video": {
                    "type": "boolean",
                    "default": False,
                },
                "use_character_voices": {
                    "type": "boolean",
                    "default": True,
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "pixverse_video": {
        "name": "PixVerse 7.0",
        "type": "video",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "maxLength": 20000,
                    "description": "Optional directions; leave out to let the model decide.",
                    "default": "",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["pixverse-7.0"],
                    "description": "The model variant to generate with.",
                    "default": "pixverse-7.0",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["21:9", "16:9", "3:2", "4:3", "1:1", "3:4", "2:3", "9:16"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "16:9",
                },
                "resolution": {
                    "type": "string",
                    "enum": ["480p", "720p", "1080p", "2k"],
                    "description": "Output resolution token.",
                    "default": "480p",
                },
                "duration": {
                    "type": "string",
                    "enum": ["3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "31", "32", "33", "34", "35", "36", "37", "38", "39", "40", "41", "42", "43", "44", "45", "46", "47", "48", "49", "50", "51", "52", "53", "54", "55", "56", "57", "58", "59", "60"],
                    "description": "Clip length in seconds, as a token.",
                    "default": "3",
                },
                "first_image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The first frame image. An https URL or a data URL.",
                },
                "image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The reference image. An https URL or a data URL.",
                },
                "additional_images": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "Additional reference images. Each an https URL or a data URL.",
                },
                "videos": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "The source videos. Each an https URL or a data URL.",
                },
                "audio": {
                    "type": "boolean",
                    "default": True,
                },
                "use_character_voices": {
                    "type": "boolean",
                    "default": True,
                },
            },
            "additionalProperties": True,
            "required": [],
        },
    },
    "plum": {
        "name": "Plum",
        "type": "video",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["plum", "plum-max", "plum-fast"],
                    "description": "The model variant to generate with.",
                    "default": "plum-fast",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["16:9", "9:16", "1:1", "4:3", "3:4", "21:9"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "16:9",
                },
                "resolution": {
                    "type": "string",
                    "enum": ["768P", "2K", "480P"],
                    "description": "Output resolution token.",
                    "default": "480P",
                },
                "duration": {
                    "type": "string",
                    "enum": ["4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15"],
                    "description": "Clip length in seconds, as a token.",
                    "default": "5",
                },
                "first_image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The first frame image. An https URL or a data URL.",
                },
                "last_image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The last frame image. An https URL or a data URL.",
                },
                "image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The reference image. An https URL or a data URL.",
                },
                "additional_images": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "Additional reference images. Each an https URL or a data URL.",
                },
                "videos": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "The source videos. Each an https URL or a data URL.",
                },
                "use_character_voices": {
                    "type": "boolean",
                    "default": True,
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "seedance": {
        "name": "Seedance",
        "type": "video",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["seedance-2.0-mini", "seedance-2.0-fast", "seedance-2.0", "seedance-2.5-flash", "seedance-2.5", "seedance-2.6", "seedance-2.6-flash"],
                    "description": "The model variant to generate with.",
                    "default": "seedance-2.5",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["16:9", "9:16", "1:1"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "16:9",
                },
                "resolution": {
                    "type": "string",
                    "enum": ["480p", "720p", "1080p", "4k"],
                    "description": "Output resolution token.",
                    "default": "480p",
                },
                "duration": {
                    "type": "string",
                    "enum": ["4", "5", "8", "10", "15", "20", "25", "30"],
                    "description": "Clip length in seconds, as a token.",
                    "default": "4",
                },
                "image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The reference image. An https URL or a data URL.",
                },
                "additional_images": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "Additional reference images. Each an https URL or a data URL.",
                },
                "videos": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "The source videos. Each an https URL or a data URL.",
                },
                "draft": {
                    "type": "boolean",
                    "description": "Make a draft: a 480p take that can be finished later, as the same take, at 1080p or 4k. Only on seedance-2.5 at 480p; ignored otherwise.",
                },
                "draft_source_id": {
                    "type": "string",
                    "description": "Finish a draft: the request id of one of your drafts, sent with the draft's own config and the `resolution` to finish it at (1080p or 4k).",
                },
                "use_character_voices": {
                    "type": "boolean",
                    "default": True,
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "wan_3": {
        "name": "Wan 3.0",
        "type": "video",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["wan-3.0"],
                    "description": "The model variant to generate with.",
                    "default": "wan-3.0",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["16:9", "4:3", "1:1", "3:4", "9:16"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "16:9",
                },
                "resolution": {
                    "type": "string",
                    "enum": ["480p", "720p", "1080p"],
                    "description": "Output resolution token.",
                    "default": "480p",
                },
                "duration": {
                    "type": "string",
                    "enum": ["2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30"],
                    "description": "Clip length in seconds, as a token.",
                    "default": "3",
                },
                "first_image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The first frame image. An https URL or a data URL.",
                },
                "last_image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The last frame image. An https URL or a data URL.",
                },
                "image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The reference image. An https URL or a data URL.",
                },
                "additional_images": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "Additional reference images. Each an https URL or a data URL.",
                },
                "videos": {
                    "type": "array",
                    "items": {
                        "anyOf": [
                            {
                                "type": "string",
                                "format": "uri",
                            },
                            {
                                "type": "string",
                                "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                            },
                        ],
                    },
                    "description": "The source videos. Each an https URL or a data URL.",
                },
                "audio": {
                    "type": "boolean",
                    "default": True,
                },
                "prompt_extend": {
                    "type": "boolean",
                    "default": False,
                },
                "use_character_voices": {
                    "type": "boolean",
                    "default": True,
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "wan_22": {
        "name": "Wan Video v2.2",
        "type": "video",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["wan22-video", "wan22-video-lightning"],
                    "description": "The model variant to generate with.",
                    "default": "wan22-video",
                },
                "aspect_ratio": {
                    "type": "string",
                    "enum": ["21:9", "16:9", "3:2", "5:4", "1:1", "4:5", "2:3", "9:16", "9:21"],
                    "description": "Aspect ratio as `W:H`.",
                    "default": "16:9",
                },
                "resolution": {
                    "type": "string",
                    "enum": ["240p", "360p", "480p", "720p"],
                    "description": "Output resolution token.",
                    "default": "240p",
                },
                "first_image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The first frame image. An https URL or a data URL.",
                },
                "negative_prompt": {
                    "type": "string",
                    "default": "",
                },
                "num_inference_steps": {
                    "type": "number",
                    "default": 15,
                },
                "guidance_scale": {
                    "type": "number",
                    "default": 4,
                },
                "flow_shift": {
                    "type": "number",
                    "default": 12,
                },
                "num_frames": {
                    "type": "number",
                    "default": 81,
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "eleven_music": {
        "name": "Eleven Music",
        "type": "audio",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["eleven-music-v2.5"],
                    "description": "The model variant to generate with.",
                    "default": "eleven-music-v2.5",
                },
                "duration": {
                    "type": "string",
                    "enum": ["10", "30", "60", "120", "180", "300"],
                    "description": "Clip length in seconds, as a token.",
                    "default": "30",
                },
                "instrumental": {
                    "type": "boolean",
                    "default": False,
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "eleven_speech": {
        "name": "Eleven Speech",
        "type": "audio",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["eleven-v4"],
                    "description": "The model variant to generate with.",
                    "default": "eleven-v4",
                },
                "voice": {
                    "type": "string",
                    "enum": ["darian", "talia", "elara", "baxter", "eldrin", "elowen", "kaelen", "lawrence", "alicia", "maisie", "warren", "jade", "caleb", "sawyer", "florence", "wyatt"],
                    "description": "The voice that speaks the prompt.",
                    "default": "darian",
                },
                "stability": {
                    "type": "number",
                    "default": 0.5,
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "minimax_music": {
        "name": "MiniMax Music 3",
        "type": "audio",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["minimax-music-3"],
                    "description": "The model variant to generate with.",
                    "default": "minimax-music-3",
                },
                "duration": {
                    "type": "string",
                    "enum": ["30", "60", "120", "180", "240", "300"],
                    "description": "Clip length in seconds, as a token.",
                    "default": "120",
                },
                "lyrics": {
                    "type": "string",
                    "default": "",
                },
                "instrumental": {
                    "type": "boolean",
                    "default": False,
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "seed_audio": {
        "name": "Seed Audio",
        "type": "audio",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["seed-audio-1.5", "seed-audio-1.0"],
                    "description": "The model variant to generate with.",
                    "default": "seed-audio-1.5",
                },
                "duration": {
                    "type": "string",
                    "enum": ["5", "10", "30", "60", "90", "120", "180", "240", "300", "360"],
                    "description": "Clip length in seconds, as a token.",
                    "default": "5",
                },
                "image": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The reference image. An https URL or a data URL.",
                },
                "video": {
                    "anyOf": [
                        {
                            "type": "string",
                            "format": "uri",
                        },
                        {
                            "type": "string",
                            "pattern": "^data:[^;,]+(?:;[^;,]+)*;base64,",
                        },
                    ],
                    "description": "The source video. An https URL or a data URL.",
                },
                "sample_rate": {
                    "type": "number",
                    "default": 48000,
                },
                "speech_rate": {
                    "type": "number",
                    "default": 0,
                },
                "loudness_rate": {
                    "type": "number",
                    "default": 0,
                },
                "pitch_rate": {
                    "type": "number",
                    "default": 0,
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
    "seed_tts": {
        "name": "Seed TTS",
        "type": "audio",
        "schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 20000,
                    "description": "The text prompt.",
                },
                "seed": {
                    "anyOf": [
                        {
                            "type": "integer",
                        },
                        {
                            "type": "null",
                        },
                    ],
                    "description": "Integer seed for reproducible output; omit or send null for a random seed.",
                },
                "model_id": {
                    "type": "string",
                    "enum": ["seed-tts-3.0"],
                    "description": "The model variant to generate with.",
                    "default": "seed-tts-3.0",
                },
                "voice": {
                    "type": "string",
                    "enum": ["allison", "margaret", "megan", "daphne", "naomi", "natasha", "charlotte", "harriet", "dean", "nigel", "julian", "orion", "jasper", "rory", "harrison", "barnaby", "callum", "lucia", "renata", "diego", "elodie", "antoine", "stella", "sven", "matteo", "camila", "thiago", "haruka", "hiro", "minji", "jaeho", "xiaohe", "xiaotian", "fatma", "youssef", "aditi", "irina"],
                    "description": "The voice that speaks the prompt.",
                    "default": "allison",
                },
                "language": {
                    "type": "string",
                    "enum": ["auto", "af", "am", "ar", "as", "ast", "az", "be", "bg", "bn", "bs", "ca", "ceb", "ckb", "cs", "cy", "da", "de", "el", "en", "en-GB", "es", "es-MX", "et", "fa", "fi", "fil", "fr", "fuv", "gl", "gu", "ha", "he", "hi", "hr", "hu", "hy", "id", "ig", "is", "it", "ja", "jv", "ka", "kam", "kea", "kk", "km", "kn", "ko", "ky", "lb", "lg", "ln", "lo", "lt", "luo", "lv", "mi", "mk", "ml", "mn", "mr", "ms", "mt", "my", "ne", "nl", "no", "nso", "ny", "oc", "ory", "pa", "pl", "ps", "pt", "pt-BR", "ro", "ru", "sd", "sk", "sl", "sn", "sq", "sr", "sv", "sw", "ta", "te", "tg", "th", "tr", "uk", "umb", "ur", "uz", "vi", "wo", "xh", "yo", "yue", "zh", "zh-CN-x-beijing", "zh-CN-x-changsha", "zh-CN-x-dongbei", "zh-CN-x-henan", "zh-CN-x-hubei", "zh-CN-x-kejia", "zh-CN-x-minnan", "zh-CN-x-nanchang", "zh-CN-x-nanjing", "zh-CN-x-shaanxi", "zh-CN-x-shandong", "zh-CN-x-shanghai", "zh-CN-x-sichuan", "zh-CN-x-taiwan", "zh-CN-x-tangshan", "zh-CN-x-tianjin", "zu"],
                    "description": "One of the listed tokens.",
                    "default": "auto",
                },
                "speed": {
                    "type": "number",
                    "default": 1,
                },
                "pitch": {
                    "type": "number",
                    "default": 0,
                },
            },
            "required": ["prompt"],
            "additionalProperties": True,
        },
    },
}
"""Every architecture in the spec this SDK was generated from, by id."""

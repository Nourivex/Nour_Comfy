from .checkpoint_hub_xl import NourivexCheckpointHubXL
from .detailer_prompt_xl import NourivexDetailerPromptXL
from .image_route_toggle import NourivexImageRouteToggle
from .image_scale_total_pixels import NourivexImageScaleToTotalPixels
from .io_bridge_nodes import (
    NourivexImageUpscaleWithModel,
    NourivexLoadImage,
    NourivexPreviewImage,
    NourivexUpscaleModelLoader,
)
from .latent_route_toggle import NourivexLatentRouteToggle
from .lora_stack_xl import NourivexLoraStackXL
from .prompt_forge_xl import NourivexPromptForgeXL


NODE_CLASS_MAPPINGS = {
    "Nourivex Checkpoint Hub XL": NourivexCheckpointHubXL,
    "Nourivex Image Route Toggle": NourivexImageRouteToggle,
    "Nourivex Prompt Forge XL": NourivexPromptForgeXL,
    "Nourivex LoRA Stack XL": NourivexLoraStackXL,
    "Nourivex Detailer Prompt XL": NourivexDetailerPromptXL,
    "Image Scale To Total Pixels (SDXL Safe)": NourivexImageScaleToTotalPixels,
    "Nourivex Load Image": NourivexLoadImage,
    "Nourivex Preview Image": NourivexPreviewImage,
    "Nourivex Upscale Model Loader": NourivexUpscaleModelLoader,
    "Nourivex Image Upscale With Model": NourivexImageUpscaleWithModel,
    "Nourivex Latent Route Toggle": NourivexLatentRouteToggle,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "Nourivex Checkpoint Hub XL": "Nourivex Checkpoint Hub XL",
    "Nourivex Image Route Toggle": "Nourivex Image Route Toggle",
    "Nourivex Prompt Forge XL": "Nourivex Prompt Forge XL",
    "Nourivex LoRA Stack XL": "Nourivex LoRA Stack XL",
    "Nourivex Detailer Prompt XL": "Nourivex Detailer Prompt XL",
    "Image Scale To Total Pixels (SDXL Safe)": "Image Scale To Total Pixels (SDXL Safe)",
    "Nourivex Load Image": "Nourivex Load Image",
    "Nourivex Preview Image": "Nourivex Preview Image",
    "Nourivex Upscale Model Loader": "Nourivex Upscale Model Loader",
    "Nourivex Image Upscale With Model": "Nourivex Image Upscale With Model",
    "Nourivex Latent Route Toggle": "Nourivex Latent Route Toggle",
}


__all__ = [
    "NODE_CLASS_MAPPINGS",
    "NODE_DISPLAY_NAME_MAPPINGS",
    "NourivexCheckpointHubXL",
    "NourivexImageRouteToggle",
    "NourivexPromptForgeXL",
    "NourivexLoraStackXL",
    "NourivexDetailerPromptXL",
    "NourivexImageScaleToTotalPixels",
    "NourivexLoadImage",
    "NourivexPreviewImage",
    "NourivexUpscaleModelLoader",
    "NourivexImageUpscaleWithModel",
    "NourivexLatentRouteToggle",
]

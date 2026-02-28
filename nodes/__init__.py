from .checkpoint_hub_xl import NourivexCheckpointHubXL
from .detailer_prompt_xl import NourivexDetailerPromptXL
from .image_route_toggle import NourivexImageRouteToggle
from .image_scale_total_pixels import NourivexImageScaleToTotalPixels
from .lora_stack_xl import NourivexLoraStackXL
from .prompt_forge_xl import NourivexPromptForgeXL


NODE_CLASS_MAPPINGS = {
    "Nourivex Checkpoint Hub XL": NourivexCheckpointHubXL,
    "Nourivex Image Route Toggle": NourivexImageRouteToggle,
    "Nourivex Prompt Forge XL": NourivexPromptForgeXL,
    "Nourivex LoRA Stack XL": NourivexLoraStackXL,
    "Nourivex Detailer Prompt XL": NourivexDetailerPromptXL,
    "Image Scale To Total Pixels (SDXL Safe)": NourivexImageScaleToTotalPixels,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "Nourivex Checkpoint Hub XL": "Nourivex Checkpoint Hub XL",
    "Nourivex Image Route Toggle": "Nourivex Image Route Toggle",
    "Nourivex Prompt Forge XL": "Nourivex Prompt Forge XL",
    "Nourivex LoRA Stack XL": "Nourivex LoRA Stack XL",
    "Nourivex Detailer Prompt XL": "Nourivex Detailer Prompt XL",
    "Image Scale To Total Pixels (SDXL Safe)": "Image Scale To Total Pixels (SDXL Safe)",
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
]

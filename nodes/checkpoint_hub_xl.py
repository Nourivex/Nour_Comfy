from ..shared.comfy_compat import CheckpointLoaderSimple, get_checkpoint_choices


class NourivexCheckpointHubXL:
    @classmethod
    def INPUT_TYPES(cls):
        checkpoint_choices = get_checkpoint_choices()
        return {
            "required": {
                "checkpoint_name": (checkpoint_choices, {"default": checkpoint_choices[0]}),
                "auto_pick_sdxl": ("BOOLEAN", {"default": True}),
            }
        }

    RETURN_TYPES = ("MODEL", "CLIP", "VAE", "STRING", "INT")
    RETURN_NAMES = ("MODEL", "CLIP", "VAE", "checkpoint_used", "available_checkpoints")
    FUNCTION = "load_checkpoint"
    CATEGORY = "Nourivex/SDXL"

    _SDXL_KEYWORDS = ("sdxl", "sd_xl", "xl")
    _SDXL_PRIORITY = (
        "sd_xl_base_1.0.safetensors",
        "animaginexl",
        "real dream",
        "hyper3d",
    )

    @classmethod
    def _find_sdxl_checkpoint(cls, checkpoints):
        sdxl_candidates = [
            checkpoint
            for checkpoint in checkpoints
            if any(keyword in checkpoint.lower() for keyword in cls._SDXL_KEYWORDS)
        ]

        if not sdxl_candidates:
            return None

        sorted_candidates = sorted(sdxl_candidates, key=lambda value: value.lower())
        for priority_token in cls._SDXL_PRIORITY:
            for candidate in sorted_candidates:
                if priority_token in candidate.lower():
                    return candidate

        return sorted_candidates[0]

    def load_checkpoint(self, checkpoint_name, auto_pick_sdxl):
        checkpoints = get_checkpoint_choices()
        selected_checkpoint = checkpoint_name

        if auto_pick_sdxl:
            sdxl_checkpoint = self._find_sdxl_checkpoint(checkpoints)
            if sdxl_checkpoint is not None:
                selected_checkpoint = sdxl_checkpoint

        loader = CheckpointLoaderSimple()
        model, clip, vae = loader.load_checkpoint(selected_checkpoint)
        return model, clip, vae, selected_checkpoint, len(checkpoints)

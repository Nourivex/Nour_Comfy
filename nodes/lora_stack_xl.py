from ..shared.comfy_compat import LoraLoader, get_lora_choices


class NourivexLoraStackXL:
    @classmethod
    def INPUT_TYPES(cls):
        lora_choices = get_lora_choices()
        return {
            "required": {
                "model": ("MODEL",),
                "clip": ("CLIP",),
                "sdxl_profile": (
                    [
                        "Balanced SDXL",
                        "Character Focus",
                        "Detail Boost",
                    ],
                    {"default": "Balanced SDXL"},
                ),
                "slot1_enabled": ("BOOLEAN", {"default": True}),
                "slot1_lora": (lora_choices, {"default": "None"}),
                "slot1_strength_model": ("FLOAT", {"default": 0.8, "min": -4.0, "max": 4.0, "step": 0.05}),
                "slot1_strength_clip": ("FLOAT", {"default": 0.8, "min": -4.0, "max": 4.0, "step": 0.05}),
                "slot2_enabled": ("BOOLEAN", {"default": True}),
                "slot2_lora": (lora_choices, {"default": "None"}),
                "slot2_strength_model": ("FLOAT", {"default": 0.5, "min": -4.0, "max": 4.0, "step": 0.05}),
                "slot2_strength_clip": ("FLOAT", {"default": 0.5, "min": -4.0, "max": 4.0, "step": 0.05}),
                "slot3_enabled": ("BOOLEAN", {"default": False}),
                "slot3_lora": (lora_choices, {"default": "None"}),
                "slot3_strength_model": ("FLOAT", {"default": 0.35, "min": -4.0, "max": 4.0, "step": 0.05}),
                "slot3_strength_clip": ("FLOAT", {"default": 0.35, "min": -4.0, "max": 4.0, "step": 0.05}),
                "slot4_enabled": ("BOOLEAN", {"default": False}),
                "slot4_lora": (lora_choices, {"default": "None"}),
                "slot4_strength_model": ("FLOAT", {"default": 0.25, "min": -4.0, "max": 4.0, "step": 0.05}),
                "slot4_strength_clip": ("FLOAT", {"default": 0.25, "min": -4.0, "max": 4.0, "step": 0.05}),
                "slot5_enabled": ("BOOLEAN", {"default": False}),
                "slot5_lora": (lora_choices, {"default": "None"}),
                "slot5_strength_model": ("FLOAT", {"default": 0.2, "min": -4.0, "max": 4.0, "step": 0.05}),
                "slot5_strength_clip": ("FLOAT", {"default": 0.2, "min": -4.0, "max": 4.0, "step": 0.05}),
                "slot6_enabled": ("BOOLEAN", {"default": False}),
                "slot6_lora": (lora_choices, {"default": "None"}),
                "slot6_strength_model": ("FLOAT", {"default": 0.15, "min": -4.0, "max": 4.0, "step": 0.05}),
                "slot6_strength_clip": ("FLOAT", {"default": 0.15, "min": -4.0, "max": 4.0, "step": 0.05}),
            }
        }

    RETURN_TYPES = ("MODEL", "CLIP", "STRING")
    RETURN_NAMES = ("MODEL", "CLIP", "applied_loras")
    FUNCTION = "apply_stack"
    CATEGORY = "Nourivex/SDXL"

    _PROFILE_SCALE = {
        "Balanced SDXL": (1.0, 1.0),
        "Character Focus": (1.1, 1.05),
        "Detail Boost": (1.15, 0.95),
    }

    @staticmethod
    def _is_valid_slot(enabled, lora_name, strength_model, strength_clip):
        return enabled and lora_name != "None" and (abs(strength_model) > 0 or abs(strength_clip) > 0)

    def apply_stack(
        self,
        model,
        clip,
        sdxl_profile,
        slot1_enabled,
        slot1_lora,
        slot1_strength_model,
        slot1_strength_clip,
        slot2_enabled,
        slot2_lora,
        slot2_strength_model,
        slot2_strength_clip,
        slot3_enabled,
        slot3_lora,
        slot3_strength_model,
        slot3_strength_clip,
        slot4_enabled,
        slot4_lora,
        slot4_strength_model,
        slot4_strength_clip,
        slot5_enabled,
        slot5_lora,
        slot5_strength_model,
        slot5_strength_clip,
        slot6_enabled,
        slot6_lora,
        slot6_strength_model,
        slot6_strength_clip,
    ):
        model_scale, clip_scale = self._PROFILE_SCALE.get(sdxl_profile, (1.0, 1.0))
        loader = LoraLoader()

        slots = [
            (1, slot1_enabled, slot1_lora, slot1_strength_model, slot1_strength_clip),
            (2, slot2_enabled, slot2_lora, slot2_strength_model, slot2_strength_clip),
            (3, slot3_enabled, slot3_lora, slot3_strength_model, slot3_strength_clip),
            (4, slot4_enabled, slot4_lora, slot4_strength_model, slot4_strength_clip),
            (5, slot5_enabled, slot5_lora, slot5_strength_model, slot5_strength_clip),
            (6, slot6_enabled, slot6_lora, slot6_strength_model, slot6_strength_clip),
        ]

        applied = []
        current_model = model
        current_clip = clip

        for slot_id, enabled, lora_name, strength_model, strength_clip in slots:
            if not self._is_valid_slot(enabled, lora_name, strength_model, strength_clip):
                continue

            final_strength_model = float(strength_model) * model_scale
            final_strength_clip = float(strength_clip) * clip_scale

            current_model, current_clip = loader.load_lora(
                current_model,
                current_clip,
                lora_name,
                final_strength_model,
                final_strength_clip,
            )
            applied.append(
                f"S{slot_id}:{lora_name} (m={final_strength_model:.2f}, c={final_strength_clip:.2f})"
            )

        applied_text = " | ".join(applied) if applied else "No LoRA applied"
        return (current_model, current_clip, applied_text)

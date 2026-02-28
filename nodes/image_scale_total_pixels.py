import math
import importlib

import torch


class NourivexImageScaleToTotalPixels:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "image": ("IMAGE",),
                "upscale_method": (
                    ["nearest-exact", "bilinear", "bicubic", "area", "lanczos"],
                    {"default": "lanczos"},
                ),
                "total_megapixels": (
                    "FLOAT",
                    {"default": 1.0, "min": 0.1, "max": 64.0, "step": 0.05},
                ),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    RETURN_NAMES = ("IMAGE",)
    FUNCTION = "scale_to_total_pixels"
    CATEGORY = "Nourivex/SDXL"

    @staticmethod
    def _compute_target_size(width, height, total_megapixels):
        total_pixels = max(1.0, float(total_megapixels) * 1_000_000.0)
        aspect_ratio = float(width) / float(height)

        target_width = int(round(math.sqrt(total_pixels * aspect_ratio)))
        target_height = int(round(math.sqrt(total_pixels / aspect_ratio)))

        target_width = max(64, target_width)
        target_height = max(64, target_height)

        target_width = max(64, (target_width // 8) * 8)
        target_height = max(64, (target_height // 8) * 8)
        return target_width, target_height

    @staticmethod
    def _resize_fallback(image, target_width, target_height, upscale_method):
        mode_map = {
            "nearest-exact": "nearest",
            "bilinear": "bilinear",
            "bicubic": "bicubic",
            "area": "area",
            "lanczos": "bicubic",
        }
        mode = mode_map.get(upscale_method, "bicubic")
        image_chw = image.permute(0, 3, 1, 2)

        if mode in ("bilinear", "bicubic"):
            resized = torch.nn.functional.interpolate(
                image_chw,
                size=(target_height, target_width),
                mode=mode,
                align_corners=False,
            )
        else:
            resized = torch.nn.functional.interpolate(
                image_chw,
                size=(target_height, target_width),
                mode=mode,
            )

        return resized.permute(0, 2, 3, 1).clamp(0.0, 1.0)

    def scale_to_total_pixels(self, image, upscale_method, total_megapixels):
        batch, height, width, channels = image.shape
        if channels != 3:
            image = image[..., :3]

        target_width, target_height = self._compute_target_size(width, height, total_megapixels)

        try:
            comfy_utils = importlib.import_module("comfy.utils")
            common_upscale = getattr(comfy_utils, "common_upscale")

            image_chw = image.movedim(-1, 1)
            upscaled = common_upscale(
                image_chw,
                target_width,
                target_height,
                upscale_method,
                "disabled",
            )
            result = upscaled.movedim(1, -1)
            return (result.clamp(0.0, 1.0),)
        except Exception:
            result = self._resize_fallback(image, target_width, target_height, upscale_method)
            return (result,)

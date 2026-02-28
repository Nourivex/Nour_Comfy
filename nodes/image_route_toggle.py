class NourivexImageRouteToggle:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "image_base": ("IMAGE",),
                "image_upscaled": ("IMAGE",),
                "use_upscale": ("BOOLEAN", {"default": False}),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    RETURN_NAMES = ("IMAGE",)
    FUNCTION = "select_image"
    CATEGORY = "Nourivex/Utility"

    def select_image(self, image_base, image_upscaled, use_upscale):
        if use_upscale:
            return (image_upscaled,)
        return (image_base,)

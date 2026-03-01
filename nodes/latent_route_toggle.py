class NourivexLatentRouteToggle:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "latent_a": ("LATENT",),
                "latent_b": ("LATENT",),
                "use_latent_b": ("BOOLEAN", {"default": False}),
            }
        }

    RETURN_TYPES = ("LATENT",)
    RETURN_NAMES = ("LATENT",)
    FUNCTION = "select_latent"
    CATEGORY = "Nourivex/Utility"

    def select_latent(self, latent_a, latent_b, use_latent_b):
        if use_latent_b:
            return (latent_b,)
        return (latent_a,)

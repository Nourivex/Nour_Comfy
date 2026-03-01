import importlib


def _resolve_core_attr(attr_name, module_candidates):
    for module_name in module_candidates:
        try:
            module = importlib.import_module(module_name)
            attr_value = getattr(module, attr_name, None)
            if attr_value is not None:
                return attr_value
        except Exception:
            continue
    return None


CoreLoadImage = _resolve_core_attr("LoadImage", ("nodes",))
CorePreviewImage = _resolve_core_attr("PreviewImage", ("nodes",))
CoreUpscaleModelLoader = _resolve_core_attr(
    "UpscaleModelLoader",
    (
        "nodes",
        "comfy_extras.nodes_upscale_model",
    ),
)
CoreImageUpscaleWithModel = _resolve_core_attr(
    "ImageUpscaleWithModel",
    (
        "nodes",
        "comfy_extras.nodes_upscale_model",
    ),
)


class NourivexLoadImage:
    @classmethod
    def INPUT_TYPES(cls):
        if CoreLoadImage is None:
            return {
                "required": {
                    "image": ("STRING", {"default": "input.png"}),
                }
            }
        return CoreLoadImage.INPUT_TYPES()

    RETURN_TYPES = ("IMAGE", "MASK")
    RETURN_NAMES = ("IMAGE", "MASK")
    FUNCTION = "load"
    CATEGORY = "Nourivex/IO"

    def load(self, image, upload=None):
        if CoreLoadImage is None:
            raise RuntimeError("Nourivex Load Image requires ComfyUI runtime")

        loader = CoreLoadImage()
        return loader.load_image(image)


class NourivexPreviewImage:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "images": ("IMAGE",),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    RETURN_NAMES = ("IMAGE",)
    FUNCTION = "preview"
    CATEGORY = "Nourivex/IO"
    OUTPUT_NODE = True

    def preview(self, images):
        if CorePreviewImage is not None:
            try:
                preview_node = CorePreviewImage()
                preview_node.save_images(images, "NourivexPreview")
            except Exception:
                pass
        return (images,)


class NourivexUpscaleModelLoader:
    @classmethod
    def INPUT_TYPES(cls):
        if CoreUpscaleModelLoader is None:
            return {
                "required": {
                    "model_name": ("STRING", {"default": "4x-UltraSharpV2.safetensors"}),
                }
            }
        return CoreUpscaleModelLoader.INPUT_TYPES()

    RETURN_TYPES = ("UPSCALE_MODEL",)
    RETURN_NAMES = ("UPSCALE_MODEL",)
    FUNCTION = "load_model"
    CATEGORY = "Nourivex/IO"

    def load_model(self, model_name):
        if CoreUpscaleModelLoader is None:
            raise RuntimeError("Nourivex Upscale Model Loader requires ComfyUI runtime")

        loader = CoreUpscaleModelLoader()
        return loader.load_model(model_name)


class NourivexImageUpscaleWithModel:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "upscale_model": ("UPSCALE_MODEL",),
                "image": ("IMAGE",),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    RETURN_NAMES = ("IMAGE",)
    FUNCTION = "upscale"
    CATEGORY = "Nourivex/IO"

    def upscale(self, upscale_model, image):
        if CoreImageUpscaleWithModel is None:
            raise RuntimeError("Nourivex Image Upscale With Model requires ComfyUI runtime")

        node = CoreImageUpscaleWithModel()
        return node.upscale(upscale_model, image)

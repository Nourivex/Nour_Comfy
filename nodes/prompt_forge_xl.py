import torch

from ..shared.text_utils import clean_prompt_parts, encode_conditioning


class NourivexPromptForgeXL:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "clip": ("CLIP",),
                "character_prompt": (
                    "STRING",
                    {
                        "multiline": True,
                        "default": "[deskripsi baju/karakter lu]",
                    },
                ),
                "positive_base": (
                    "STRING",
                    {
                        "multiline": True,
                        "default": "lazypos, (full body:1.2), masterpiece, highres",
                    },
                ),
                "negative_base": (
                    "STRING",
                    {
                        "multiline": True,
                        "default": "lazyneg, (low quality:1.4), blurry, deformed",
                    },
                ),
                "style_preset": (
                    [
                        "None",
                        "Photoreal Editorial",
                        "Cinematic Teal Orange",
                        "Ultra Beauty Portrait",
                        "Fashion Lookbook",
                        "Lifestyle Instagram",
                        "Product Studio",
                        "Architecture Interior",
                        "Anime Modern",
                        "Anime Retro 90s",
                        "Manga Ink",
                        "3D Render Stylized",
                        "Pixar-like Stylized",
                        "Cyberpunk Neon",
                        "Dark Fantasy",
                        "Fantasy Artstation",
                        "Sci-Fi Concept Art",
                        "Game Key Visual",
                        "Minimal Flat Illustration",
                    ],
                    {"default": "Photoreal Editorial"},
                ),
                "example_prompt": (
                    [
                        "None",
                        "Nuwa SciFi Goddess",
                        "Streetwear Heroine",
                        "Knight Commander",
                        "Elegant Casual",
                    ],
                    {"default": "None"},
                ),
                "size_preset": (
                    [
                        "1:1 1024x1024",
                        "2:3 832x1216",
                        "3:2 1216x832",
                        "9:16 768x1344",
                        "16:9 1344x768",
                    ],
                    {"default": "1:1 1024x1024"},
                ),
                "use_custom_size": ("BOOLEAN", {"default": False}),
                "custom_width": (
                    "INT",
                    {"default": 1024, "min": 256, "max": 2048, "step": 64},
                ),
                "custom_height": (
                    "INT",
                    {"default": 1024, "min": 256, "max": 2048, "step": 64},
                ),
                "batch_size": (
                    "INT",
                    {"default": 1, "min": 1, "max": 8, "step": 1},
                ),
            }
        }

    RETURN_TYPES = ("CONDITIONING", "CONDITIONING", "LATENT", "INT", "INT", "STRING", "STRING")
    RETURN_NAMES = (
        "positive",
        "negative",
        "latent",
        "width",
        "height",
        "positive_text",
        "negative_text",
    )
    FUNCTION = "build"
    CATEGORY = "Nourivex/SDXL"

    _STYLE_POS = {
        "None": "",
        "Photoreal Editorial": "photorealistic, editorial photography, natural skin texture, high dynamic range, detailed lighting",
        "Cinematic Teal Orange": "cinematic color grading, teal and orange tones, dramatic rim light, film still composition",
        "Ultra Beauty Portrait": "beauty portrait, flawless yet natural skin, soft key light, catchlights, ultra detailed face",
        "Fashion Lookbook": "fashion lookbook, premium wardrobe details, clean studio or street composition, magazine quality",
        "Lifestyle Instagram": "lifestyle photography, trendy social media aesthetic, natural candid pose, balanced contrast",
        "Product Studio": "studio product shot style, clean gradients, controlled highlights, sharp material detail",
        "Architecture Interior": "architectural interior photography, wide-angle composition, realistic materials, global illumination",
        "Anime Modern": "modern anime illustration, clean lineart, vibrant cel shading, polished character rendering",
        "Anime Retro 90s": "90s anime aesthetic, soft grain, retro color palette, hand-painted cel vibe",
        "Manga Ink": "manga style, inked linework, screentone texture, monochrome comic shading",
        "3D Render Stylized": "stylized 3d render, global illumination, smooth surfaces, high-poly details",
        "Pixar-like Stylized": "stylized character render, expressive proportions, soft cinematic lighting, family animation feel",
        "Cyberpunk Neon": "cyberpunk aesthetic, neon rim light, futuristic atmosphere, reflective materials",
        "Dark Fantasy": "dark fantasy mood, volumetric fog, dramatic contrast, mystical ambience",
        "Fantasy Artstation": "epic fantasy concept art, painterly details, cinematic atmosphere, heroic composition",
        "Sci-Fi Concept Art": "sci-fi concept art, hard surface details, futuristic environment design, cinematic scale",
        "Game Key Visual": "AAA game key visual, dynamic composition, strong focal point, high contrast lighting",
        "Minimal Flat Illustration": "minimal flat illustration, clean shapes, limited palette, simple vector-like shading",
    }

    _STYLE_NEG = {
        "None": "",
        "Photoreal Editorial": "cartoon, anime lineart, low detail skin, plastic texture",
        "Cinematic Teal Orange": "flat lighting, washed cinematic colors, poor contrast",
        "Ultra Beauty Portrait": "harsh pores, blemish artifacts, asymmetrical face, cross-eye",
        "Fashion Lookbook": "wrinkled messy clothes, low texture fabric, bad anatomy",
        "Lifestyle Instagram": "overprocessed hdr, uncanny skin smoothing, awkward pose",
        "Product Studio": "dirty background, noisy texture, distorted perspective",
        "Architecture Interior": "warped walls, bent lines, fisheye distortion, clutter noise",
        "Anime Modern": "muddy outlines, photoreal skin pores, low saturation anime colors",
        "Anime Retro 90s": "modern hyperreal render, excessive sharpness, digital artifacts",
        "Manga Ink": "full color render, painterly blur, grayscale banding",
        "3D Render Stylized": "flat 2d lineart, low-poly jagged edges, texture seams",
        "Pixar-like Stylized": "hyperreal horror face, uncanny expression, hard shadows",
        "Cyberpunk Neon": "washed colors, low saturation",
        "Dark Fantasy": "overexposed, cheerful bright background",
        "Fantasy Artstation": "flat composition, low detail armor, bland background",
        "Sci-Fi Concept Art": "fantasy medieval style only, low-tech props, blurry hard-surface",
        "Game Key Visual": "static composition, weak focal point, low contrast",
        "Minimal Flat Illustration": "photoreal textures, noisy shading, complex over-detail",
    }

    _EXAMPLES = {
        "None": "",
        "Nuwa SciFi Goddess": "Neo-Hanfu imperial goddess, very long black hair with blue fiber-optic tips, mechanical serpent lower body, silver mirror eyes, elegant pose, full body",
        "Streetwear Heroine": "young woman in modern streetwear jacket, detailed accessories, confident standing pose, full body",
        "Knight Commander": "fantasy knight commander with ornate armor, cape, heroic stance, full body",
        "Elegant Casual": "elegant casual fashion, clean makeup, detailed fabric folds, full body",
    }

    _SIZE_PRESETS = {
        "1:1 1024x1024": (1024, 1024),
        "2:3 832x1216": (832, 1216),
        "3:2 1216x832": (1216, 832),
        "9:16 768x1344": (768, 1344),
        "16:9 1344x768": (1344, 768),
    }

    def build(
        self,
        clip,
        character_prompt,
        positive_base,
        negative_base,
        style_preset,
        example_prompt,
        size_preset,
        use_custom_size,
        custom_width,
        custom_height,
        batch_size,
    ):
        example_text = self._EXAMPLES.get(example_prompt, "")
        if character_prompt and character_prompt.strip() and character_prompt.strip() != "[deskripsi baju/karakter lu]":
            main_character = character_prompt
        else:
            main_character = example_text

        positive_text = clean_prompt_parts(
            [
                positive_base,
                main_character,
                self._STYLE_POS.get(style_preset, ""),
            ]
        )
        negative_text = clean_prompt_parts(
            [
                negative_base,
                self._STYLE_NEG.get(style_preset, ""),
            ]
        )

        if use_custom_size:
            width = int(custom_width)
            height = int(custom_height)
        else:
            width, height = self._SIZE_PRESETS.get(size_preset, (1024, 1024))

        width = max(256, min(2048, width))
        height = max(256, min(2048, height))

        width = (width // 64) * 64
        height = (height // 64) * 64

        latent = {
            "samples": torch.zeros(
                [batch_size, 4, height // 8, width // 8],
                device="cpu",
            )
        }

        positive = encode_conditioning(clip, positive_text)
        negative = encode_conditioning(clip, negative_text)

        return (positive, negative, latent, width, height, positive_text, negative_text)

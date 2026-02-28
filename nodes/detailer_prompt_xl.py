from ..shared.text_utils import clean_prompt_parts, encode_conditioning


class NourivexDetailerPromptXL:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "clip": ("CLIP",),
                "base_positive": (
                    "STRING",
                    {
                        "multiline": True,
                        "default": "masterpiece, highres, detailed skin texture, clean anatomy",
                    },
                ),
                "base_negative": (
                    "STRING",
                    {
                        "multiline": True,
                        "default": "low quality, blurry, deformed, bad anatomy, extra limbs",
                    },
                ),
                "face_style": (
                    [
                        "Natural Face",
                        "Beauty Clean",
                        "Anime Face",
                        "Sharp Photoreal",
                    ],
                    {"default": "Beauty Clean"},
                ),
                "body_style": (
                    [
                        "Natural Body",
                        "Athletic Definition",
                        "Soft Feminine",
                        "Nuwa Mesh Consistency",
                    ],
                    {"default": "Nuwa Mesh Consistency"},
                ),
                "extra_face": (
                    "STRING",
                    {"multiline": True, "default": "detailed eyes, refined lips, clear facial structure"},
                ),
                "extra_body": (
                    "STRING",
                    {"multiline": True, "default": "torso consistency, clean waist line, consistent muscle flow"},
                ),
            }
        }

    RETURN_TYPES = ("CONDITIONING", "CONDITIONING", "CONDITIONING", "CONDITIONING", "STRING", "STRING")
    RETURN_NAMES = (
        "face_positive",
        "face_negative",
        "body_positive",
        "body_negative",
        "face_prompt_text",
        "body_prompt_text",
    )
    FUNCTION = "build"
    CATEGORY = "Nourivex/SDXL"

    _FACE_POS = {
        "Natural Face": "natural face proportions, realistic skin pores, subtle expression",
        "Beauty Clean": "beauty shot face, symmetrical features, smooth but detailed skin, sharp iris",
        "Anime Face": "anime face details, clean line facial features, expressive eyes, soft shading",
        "Sharp Photoreal": "ultra photoreal face, high-frequency skin details, crisp focus, cinematic skin lighting",
    }

    _BODY_POS = {
        "Natural Body": "natural body proportions, coherent limbs, stable body silhouette",
        "Athletic Definition": "athletic body definition, toned abs, clean muscle separation, realistic torso",
        "Soft Feminine": "soft feminine body lines, elegant waist contour, graceful posture",
        "Nuwa Mesh Consistency": "consistent torso topology, mesh-consistent abdomen, coherent muscle and cloth interaction",
    }

    _FACE_NEG = "mutated face, asymmetrical eyes, cross-eye, blurry skin, waxy skin, distorted mouth"
    _BODY_NEG = "broken torso, bad hands, extra limbs, twisted waist, melted anatomy, dislocated joints"

    def build(self, clip, base_positive, base_negative, face_style, body_style, extra_face, extra_body):
        face_positive_text = clean_prompt_parts(
            [
                base_positive,
                self._FACE_POS.get(face_style, ""),
                extra_face,
            ]
        )
        body_positive_text = clean_prompt_parts(
            [
                base_positive,
                self._BODY_POS.get(body_style, ""),
                extra_body,
            ]
        )
        face_negative_text = clean_prompt_parts([base_negative, self._FACE_NEG])
        body_negative_text = clean_prompt_parts([base_negative, self._BODY_NEG])

        face_positive = encode_conditioning(clip, face_positive_text)
        face_negative = encode_conditioning(clip, face_negative_text)
        body_positive = encode_conditioning(clip, body_positive_text)
        body_negative = encode_conditioning(clip, body_negative_text)

        return (
            face_positive,
            face_negative,
            body_positive,
            body_negative,
            face_positive_text,
            body_positive_text,
        )

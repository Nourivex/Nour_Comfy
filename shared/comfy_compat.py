try:
    import folder_paths
    from nodes import LoraLoader
    from nodes import CheckpointLoaderSimple
except Exception:
    folder_paths = None

    class LoraLoader:
        def load_lora(self, model, clip, lora_name, strength_model, strength_clip):
            return model, clip

    class CheckpointLoaderSimple:
        def load_checkpoint(self, ckpt_name):
            return None, None, None


def get_lora_choices():
    if folder_paths is None:
        return ["None"]

    lora_list = folder_paths.get_filename_list("loras")
    return ["None"] + lora_list


def get_checkpoint_choices():
    if folder_paths is None:
        return ["sd_xl_base_1.0.safetensors"]

    checkpoint_list = folder_paths.get_filename_list("checkpoints")
    return checkpoint_list if checkpoint_list else ["sd_xl_base_1.0.safetensors"]

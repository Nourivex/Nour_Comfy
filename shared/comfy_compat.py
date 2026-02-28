try:
    import folder_paths
    from nodes import LoraLoader
except Exception:
    folder_paths = None

    class LoraLoader:
        def load_lora(self, model, clip, lora_name, strength_model, strength_clip):
            return model, clip


def get_lora_choices():
    if folder_paths is None:
        return ["None"]

    lora_list = folder_paths.get_filename_list("loras")
    return ["None"] + lora_list

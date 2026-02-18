from pathlib import Path


IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tif", ".tiff"}


class AutoTaggingTextSaver:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "text_input": ("STRING", {"multiline": True, "forceInput": True}),
                "save_directory": ("STRING", {"default": "", "multiline": False}),
            }
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("status",)
    FUNCTION = "save"
    CATEGORY = "utils/text"
    OUTPUT_NODE = True
    INPUT_IS_LIST = True

    @staticmethod
    def _normalize_tags(raw_text_input):
        tags = []
        if isinstance(raw_text_input, list):
            for item in raw_text_input:
                if isinstance(item, list):
                    tags.extend(str(v) for v in item)
                else:
                    tags.append(str(item))
            return tags

        text = str(raw_text_input)
        return [line for line in text.splitlines() if line.strip()]

    @staticmethod
    def _normalize_directory(raw_directory):
        if isinstance(raw_directory, list):
            return str(raw_directory[0]) if raw_directory else ""
        return str(raw_directory)

    def save(self, text_input, save_directory):
        tags = self._normalize_tags(text_input)
        directory = self._normalize_directory(save_directory).strip()

        if not directory:
            message = "save_directory is empty."
            print(f"[AutoTaggingTextSaver] {message}")
            return {"ui": {"text": [message]}, "result": (message,)}

        target_dir = Path(directory)
        if not target_dir.exists() or not target_dir.is_dir():
            message = f"save_directory is not a valid directory: {target_dir}"
            print(f"[AutoTaggingTextSaver] {message}")
            return {"ui": {"text": [message]}, "result": (message,)}

        image_files = sorted(
            [
                p
                for p in target_dir.iterdir()
                if p.is_file() and p.suffix.lower() in IMAGE_EXTENSIONS
            ],
            key=lambda p: p.name.lower(),
        )

        if not image_files:
            message = f"No image files found in: {target_dir}"
            print(f"[AutoTaggingTextSaver] {message}")
            return {"ui": {"text": [message]}, "result": (message,)}

        if not tags:
            message = "No tags received from text_input."
            print(f"[AutoTaggingTextSaver] {message}")
            return {"ui": {"text": [message]}, "result": (message,)}

        write_count = min(len(image_files), len(tags))
        for i in range(write_count):
            txt_path = image_files[i].with_suffix(".txt")
            txt_path.write_text(tags[i], encoding="utf-8")

        if len(image_files) == len(tags):
            message = f"Saved {write_count} tag files in {target_dir}"
        else:
            message = (
                f"Saved {write_count} tag files in {target_dir}. "
                f"image_count={len(image_files)}, tag_count={len(tags)}"
            )
        print(f"[AutoTaggingTextSaver] {message}")
        return {"ui": {"text": [message]}, "result": (message,)}


NODE_CLASS_MAPPINGS = {
    "AutoTaggingTextSaver": AutoTaggingTextSaver,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "AutoTaggingTextSaver": "Auto Tagging Text Saver",
}

# ComfyUI-AutoTaggingSaver

Custom ComfyUI node to save tag text as `.txt` files next to image files.

## Node

- Display name: `Auto Tagging Text Saver`
- Class name: `AutoTaggingTextSaver`
- Category: `utils/text`

## Inputs

- `text_input` (`STRING`, force input):  
  Connect this to the text output from WD14 Tagger.  
  Supports list-style multi-item input and multiline text.
- `save_directory` (`STRING`):  
  Directory path containing target image files.

## What it does

1. Reads tags from `text_input`.
2. Finds image files in `save_directory` with extensions:
   - `.png`, `.jpg`, `.jpeg`, `.webp`, `.bmp`, `.tif`, `.tiff`
3. Sorts image files by filename.
4. Writes one text file per image:
   - `image001.png` -> `image001.txt`
   - `photo_a.jpg` -> `photo_a.txt`

If the number of images and tags differs, it saves up to the smaller count and returns a status message.

## Typical workflow

1. Add `WD14 Tagger`.
2. Add `Auto Tagging Text Saver`.
3. Connect WD14 Tagger text output to `text_input`.
4. Set `save_directory` to your image folder.
5. Queue prompt.

## Notes

- The node assumes tag order matches image filename order in `save_directory`.
- Existing `.txt` files with the same name will be overwritten.

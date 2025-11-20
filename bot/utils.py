import io
from PIL import Image


MAX_SIZE = 6 * 1024 * 1024
MIN_W, MIN_H = 600, 600
OUTPUT_DPI = 200
ALLOWED = {"JPEG", "JPG", "PNG", "WEBP", "BMP", "TIFF"}

def validate_image_bytes(byte_data: bytes):
    if len(byte_data) > MAX_SIZE:
        return False, "File too large."
    try:
        image = Image.open(io.BytesIO(byte_data))
        fmt = (image.format or "").upper()
        if fmt not in ALLOWED:
            return False, f"Unsupported format: {fmt}"
        w, h = image.size
        if w < MIN_W or h < MIN_H:
            return False, f"Image too small ({w}x{h})."
    except Exception:
        return False, "Invalid or corrupted image."
    return True, ""


def images_to_pdf(image_bytes_list: list[bytes]) -> bytes:
    if not image_bytes_list:
        raise ValueError("No images provided to images_to_pdf()")

    images = []
    for b in image_bytes_list:
        img = Image.open(io.BytesIO(b))
        if img.mode != "RGB":
            img = img.convert("RGB")
        images.append(img)

    output = io.BytesIO()
    if len(images) == 1:
        images[0].save(output, "PDF")
    else:
        images[0].save(output, "PDF", save_all=True, append_images=images[1:])
    output.seek(0)
    return output.getvalue()

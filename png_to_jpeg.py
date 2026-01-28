from PIL import Image

input_path = "tests/fixtures/sample.png"
output_path = "tests/fixtures/sample_converted.jpg"

with Image.open(input_path) as img:
    # PNG may have transparency  
    if img.mode in ("RGBA", "LA"):
        background = Image.new("RGB", img.size, (255, 255, 255))  # white bg
        background.paste(img, mask=img.split()[-1])
        img = background
    else:
        img = img.convert("RGB")

    img.save(output_path, "JPEG", quality=90, optimize=True)

print("Converted PNG → JPEG")

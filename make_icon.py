from PIL import Image

img = Image.open("logo.png").convert("RGBA")

img.thumbnail((480, 480), Image.Resampling.LANCZOS)

icon = Image.new("RGBA", (512, 512), (16, 20, 27, 0))
x = (512 - img.width) // 2
y = (512 - img.height) // 2

icon.alpha_composite(img, (x, y))

icon.save(
    "icon.ico",
    format="ICO",
    sizes=[
        (16, 16),
        (32, 32),
        (48, 48),
        (64, 64),
        (128, 128),
        (256, 256)
    ]
)

print("Complete")
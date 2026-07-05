from PIL import Image

img = Image.open("icons/ob_ai_tts.png")

img.save(
    "icons/ob_ai_tts.ico",
    format="ICO",
    sizes=[
        (16,16),
        (24,24),
        (32,32),
        (48,48),
        (64,64),
        (128,128),
        (256,256)
    ]
)

print("ICO створено.")
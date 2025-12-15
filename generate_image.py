from PIL import Image, ImageDraw

# Create image
img = Image.new("RGB", (700, 250), color="black")
draw = ImageDraw.Draw(img)

# Text content
draw.text((50, 80), "CTF COMPLETE", fill=(0, 255, 0))
draw.text((50, 130), "GitHub Mining Event", fill=(0, 255, 0))
draw.text((50, 170), "Well Done!", fill=(0, 255, 0))

# Save image
img.save("completion.png")

from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math
import random

# Add centered text
def add_centered_text(canvas, text, y, font, fill=(255, 255, 255)):
    draw = ImageDraw.Draw(canvas)
    bbox = draw.textbbox((0, 0), text, font=font)
    w = bbox[2] - bbox[0]
    x = (canvas.width - w) // 2
    draw.text((x, y), text, font=font, fill=fill)

# Draw glowing circle
def draw_glow(canvas, x, y, r, color, blur=80):
    glow = Image.new("RGBA", canvas.size, (0,0,0,0))
    gdraw = ImageDraw.Draw(glow)
    gdraw.ellipse((x-r, y-r, x+r, y+r), fill=color)
    glow = glow.filter(ImageFilter.GaussianBlur(blur))
    canvas.paste(glow, (0,0), glow)

# Draw realistic medal
def draw_medal(canvas, cx, cy, scale=1.0):
    draw = ImageDraw.Draw(canvas)
    r = int(150*scale)

    # Outer glow
    draw_glow(canvas, cx, cy, r+30, (255, 223, 0, 180), blur=100)

    # Medal base with gradient
    for i in range(r, 0, -1):
        ratio = i / r
        color = (
            int(255 * ratio + 220 * (1-ratio)),  # red-yellow gold gradient
            int(215 * ratio + 180 * (1-ratio)),
            int(50 * (1-ratio))
        )
        draw.ellipse([cx-i, cy-i, cx+i, cy+i], fill=color)

    # Outer rim with lace-like edges
    rim = r
    for j in range(20):
        angle = j * 18
        x = cx + rim * math.cos(math.radians(angle))
        y = cy + rim * math.sin(math.radians(angle))
        draw.ellipse([x-5, y-5, x+5, y+5], fill=(255, 230, 100))

    # Inner ring
    r2 = int(110 * scale)
    draw.ellipse([cx-r2, cy-r2, cx+r2, cy+r2], outline=(255, 245, 180), width=6)

    # Central star
    star_points = []
    for i in range(5):
        angle = i * 144
        x = cx + r2 * 0.6 * math.cos(math.radians(angle-90))
        y = cy + r2 * 0.6 * math.sin(math.radians(angle-90))
        star_points.append((x, y))
    draw.polygon(star_points, fill=(255, 215, 0))

    # Shine reflection
    shine = Image.new("RGBA", canvas.size, (0,0,0,0))
    sdraw = ImageDraw.Draw(shine)
    sdraw.ellipse([cx-r2, cy-r2-60, cx+r2, cy], fill=(255,255,255,100))
    canvas.paste(shine, (0,0), shine)

# Background with gradient + subtle confetti
def draw_background(canvas):
    draw = ImageDraw.Draw(canvas)
    w, h = canvas.size
    # Gradient: light pink → hot pink
    for y in range(h):
        ratio = y / h
        r = int(255 * (1-ratio) + 255 * ratio)
        g = int(182 * (1-ratio) + 120 * ratio)
        b = int(193 * (1-ratio) + 200 * ratio)
        draw.line([(0, y), (w, y)], fill=(r, g, b))
    # Subtle confetti (pastel)
    confetti_colors = [(255,182,193), (255,228,225), (255,240,245), (255,222,173), (221,160,221)]
    for _ in range(200):
        x = random.randint(0, w)
        y = random.randint(0, h)
        size = random.randint(5, 12)
        color = random.choice(confetti_colors)
        draw.ellipse([x, y, x+size, y+size], fill=color)

def main():
    canvas = Image.new("RGBA", (1400, 800), (0,0,0,255))
    draw_background(canvas)
    
    try:
        title_font = ImageFont.truetype("arialbd.ttf", 60)
        subtitle_font = ImageFont.truetype("timesbd.ttf", 48)  # bigger for college text
        medal_text_font = ImageFont.truetype("arialbd.ttf", 40)
    except:
        title_font = ImageFont.load_default()
        subtitle_font = ImageFont.load_default()
        medal_text_font = ImageFont.load_default()

    # Main slogan
    add_centered_text(canvas, '"ALL IN, ALL OUT, ALL TOGETHER!"', 90, title_font, fill=(255, 230, 180))

    # Medal
    draw_medal(canvas, 700, 400, scale=1.3)

    # Text below medal
    add_centered_text(canvas, "Intramurals Champion of the Year!", 580, medal_text_font, fill=(60, 30, 0))

    # Subtitle bottom (big text)
    add_centered_text(canvas, "College of Computing and Information Sciences", 720, subtitle_font, fill=(255, 255, 255))

    canvas.save("intramurals_medal_poster.png")
    canvas.show()

if __name__ == "__main__":
    main()

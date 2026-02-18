#!/usr/bin/env python3
"""
Generate authentic 90s-style animated starfield GIF
"""
from PIL import Image, ImageDraw
import random

def create_starfield_frame(width, height, stars, twinkle_state):
    """Create a single frame of the starfield animation"""
    # Dark blue/black background (90s space aesthetic)
    img = Image.new('RGB', (width, height), color=(0, 0, 16))
    draw = ImageDraw.Draw(img)

    for star in stars:
        x, y, size, brightness_offset, twinkle_speed = star

        # Calculate brightness based on twinkle state
        brightness = 128 + int(127 * brightness_offset *
                              (1 + 0.5 * (twinkle_state * twinkle_speed) % 2 - 1))
        brightness = max(50, min(255, brightness))

        # Stars are white/yellow tinted
        color = (brightness, brightness, int(brightness * 0.9))

        if size == 1:
            # Single pixel star
            draw.point((x, y), fill=color)
        elif size == 2:
            # Small cross shape
            draw.point((x, y), fill=color)
            draw.point((x+1, y), fill=color)
            draw.point((x, y+1), fill=color)
            draw.point((x-1, y), fill=color)
            draw.point((x, y-1), fill=color)
        else:
            # Larger star (rare)
            draw.ellipse([x-1, y-1, x+1, y+1], fill=color)

    return img

def generate_starfield_gif(output_path, width=500, height=500, num_stars=100, frames=20):
    """Generate the complete animated starfield GIF"""
    # Generate star positions and properties
    stars = []
    for _ in range(num_stars):
        x = random.randint(0, width - 1)
        y = random.randint(0, height - 1)
        size = random.choices([1, 2, 3], weights=[70, 25, 5])[0]  # Mostly small stars
        brightness_offset = random.uniform(0.3, 1.0)  # Some stars dimmer than others
        twinkle_speed = random.uniform(0.8, 1.2)  # Slightly different twinkle rates
        stars.append((x, y, size, brightness_offset, twinkle_speed))

    # Generate frames
    images = []
    for frame_num in range(frames):
        twinkle_state = frame_num / frames * 2  # 0 to 2 cycle
        img = create_starfield_frame(width, height, stars, twinkle_state)
        images.append(img)

    # Save as animated GIF
    images[0].save(
        output_path,
        save_all=True,
        append_images=images[1:],
        duration=150,  # 150ms per frame = 3 second loop
        loop=0,  # Infinite loop
        optimize=True
    )

    print(f"✅ Created starfield GIF: {output_path}")
    print(f"   Size: {width}x{height}, {num_stars} stars, {frames} frames")

if __name__ == "__main__":
    output_file = "images/90s-assets/starfield-bg.gif"
    generate_starfield_gif(output_file, width=500, height=500, num_stars=100, frames=20)

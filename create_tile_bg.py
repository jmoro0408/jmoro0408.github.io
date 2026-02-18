#!/usr/bin/env python3
"""
Generate subtle tiled background GIF for 90s aesthetic
"""
from PIL import Image, ImageDraw
import random

def create_tile_frame(size, frame_num, total_frames):
    """Create a single frame of the tiled background"""
    # Very light blue base color to match the Sky Blue Pastel theme
    base_color = (232, 244, 248)  # #E8F4F8 from settings
    img = Image.new('RGB', (size, size), color=base_color)
    draw = ImageDraw.Draw(img)

    # Add very subtle stars/dots pattern
    num_stars = random.randint(3, 6)

    for _ in range(num_stars):
        x = random.randint(5, size - 5)
        y = random.randint(5, size - 5)

        # Calculate twinkle effect
        twinkle = 0.5 + 0.5 * ((frame_num / total_frames + random.random()) % 1)

        # Very subtle white/light color (barely visible)
        brightness = int(255 * twinkle * 0.3)  # Max 30% brightness difference
        star_color = (
            min(255, base_color[0] + brightness),
            min(255, base_color[1] + brightness),
            min(255, base_color[2] + brightness)
        )

        # Tiny stars (1-2 pixels)
        if random.random() < 0.7:
            # Single pixel
            draw.point((x, y), fill=star_color)
        else:
            # Small cross
            draw.point((x, y), fill=star_color)
            draw.point((x+1, y), fill=star_color)
            draw.point((x, y+1), fill=star_color)

    # Add very subtle geometric pattern (optional)
    if random.random() < 0.5:
        # Tiny circles or dots in corners
        pattern_color = (
            min(255, base_color[0] + 10),
            min(255, base_color[1] + 10),
            min(255, base_color[2] + 10)
        )
        for corner_x in [10, size - 15]:
            for corner_y in [10, size - 15]:
                draw.ellipse([corner_x, corner_y, corner_x+3, corner_y+3],
                           outline=pattern_color)

    return img

def generate_tile_bg_gif(output_path, size=100, frames=15):
    """Generate the complete tiled background GIF"""
    # Generate frames with slight variations
    images = []
    for frame_num in range(frames):
        # Set seed for reproducibility within animation but variation between frames
        random.seed(42 + frame_num)
        img = create_tile_frame(size, frame_num, frames)
        images.append(img)

    # Save as animated GIF
    images[0].save(
        output_path,
        save_all=True,
        append_images=images[1:],
        duration=300,  # 300ms per frame = 4.5 second loop (very slow)
        loop=0,  # Infinite loop
        optimize=True
    )

    print(f"✅ Created tiled background GIF: {output_path}")
    print(f"   Size: {size}x{size}, {frames} frames")
    print(f"   ⚠️  Very subtle - barely visible by design for text readability")

if __name__ == "__main__":
    output_file = "images/90s-assets/tile-bg.gif"
    generate_tile_bg_gif(output_file, size=100, frames=15)

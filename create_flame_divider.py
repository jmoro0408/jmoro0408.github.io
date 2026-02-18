#!/usr/bin/env python3
"""
Generate authentic 90s-style animated flame divider GIF
"""
from PIL import Image, ImageDraw
import random
import math

def create_flame_frame(width, height, flame_points, frame_num, total_frames):
    """Create a single frame of the flame animation"""
    # Transparent background
    img = Image.new('RGBA', (width, height), color=(0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Animate flame points
    animated_flames = []
    for x, base_height, flicker_speed, flicker_amount in flame_points:
        # Calculate flame height with animation
        animation_phase = (frame_num / total_frames + flicker_speed) * 2 * math.pi
        height_variation = math.sin(animation_phase) * flicker_amount
        flame_height = base_height + height_variation
        animated_flames.append((x, flame_height))

    # Draw flames in layers (back to front)
    for layer in range(3):
        for x, flame_height in animated_flames:
            # Different colors for different layers
            if layer == 0:  # Back layer - dark red
                color = (139, 0, 0, 180)  # Dark red
                offset = 0
                width_mult = 1.5
            elif layer == 1:  # Middle layer - orange
                color = (255, 69, 0, 200)  # Orange-red
                offset = -3
                width_mult = 1.2
            else:  # Front layer - bright orange/yellow
                color = (255, 165, 0, 220)  # Orange
                offset = -6
                width_mult = 0.8

            # Draw flame shape (elongated ellipse)
            flame_top = height // 2 + offset - int(flame_height)
            flame_bottom = height
            flame_width = int(15 * width_mult)

            # Draw pointed flame shape
            points = [
                (x, flame_top),  # Top point
                (x - flame_width // 2, flame_bottom),  # Bottom left
                (x + flame_width // 2, flame_bottom),  # Bottom right
            ]
            draw.polygon(points, fill=color)

            # Add some glow/highlights at the top
            if layer == 2:
                highlight_color = (255, 255, 100, 150)  # Yellow highlight
                draw.ellipse([
                    x - flame_width // 4,
                    flame_top - 2,
                    x + flame_width // 4,
                    flame_top + 10
                ], fill=highlight_color)

    return img

def generate_flame_divider_gif(output_path, width=600, height=40, num_flames=20, frames=8):
    """Generate the complete animated flame divider GIF"""
    # Generate flame positions and properties
    flame_points = []
    for i in range(num_flames):
        x = int((i + 0.5) * width / num_flames)
        base_height = random.uniform(15, 25)  # Flame height variation
        flicker_speed = random.uniform(0.8, 1.2)  # Different flicker rates
        flicker_amount = random.uniform(3, 6)  # How much the flame moves
        flame_points.append((x, base_height, flicker_speed, flicker_amount))

    # Generate frames
    images = []
    for frame_num in range(frames):
        img = create_flame_frame(width, height, flame_points, frame_num, frames)
        images.append(img)

    # Save as animated GIF
    images[0].save(
        output_path,
        save_all=True,
        append_images=images[1:],
        duration=100,  # 100ms per frame = 0.8 second loop (fast flicker)
        loop=0,  # Infinite loop
        optimize=True,
        transparency=0,
        disposal=2  # Clear frame before next
    )

    print(f"✅ Created flame divider GIF: {output_path}")
    print(f"   Size: {width}x{height}, {num_flames} flames, {frames} frames")

if __name__ == "__main__":
    output_file = "images/90s-assets/flame-divider.gif"
    generate_flame_divider_gif(output_file, width=600, height=40, num_flames=20, frames=8)

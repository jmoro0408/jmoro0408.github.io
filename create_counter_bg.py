#!/usr/bin/env python3
"""
Generate authentic 90s-style LED counter background GIF
"""
from PIL import Image, ImageDraw
import random

def create_counter_frame(width, height, frame_num, total_frames):
    """Create a single frame of the counter background"""
    # Dark background (black/dark gray)
    img = Image.new('RGB', (width, height), color=(10, 10, 10))
    draw = ImageDraw.Draw(img)

    # Draw LED segment placeholders (7-segment display style background)
    num_digits = 5  # Show 5 digit positions
    digit_width = width // num_digits
    segment_color_base = (0, 255, 0)  # Green LED

    # Calculate flicker effect
    flicker = 0.85 + 0.15 * ((frame_num / total_frames) % 1)

    for digit_pos in range(num_digits):
        x_offset = digit_pos * digit_width + digit_width // 2
        y_center = height // 2

        # Draw dim 7-segment display outline (all segments slightly visible)
        dim_factor = 0.15 * flicker
        segment_color_dim = (
            int(segment_color_base[0] * dim_factor),
            int(segment_color_base[1] * dim_factor),
            int(segment_color_base[2] * dim_factor)
        )

        # Segment dimensions
        seg_length = digit_width // 3
        seg_thickness = 3

        # Draw all 7 segments dimly (as background pattern)
        segments = [
            # Top
            [(x_offset - seg_length//2, y_center - seg_length),
             (x_offset + seg_length//2, y_center - seg_length)],
            # Top right
            [(x_offset + seg_length//2, y_center - seg_length),
             (x_offset + seg_length//2, y_center)],
            # Bottom right
            [(x_offset + seg_length//2, y_center),
             (x_offset + seg_length//2, y_center + seg_length)],
            # Bottom
            [(x_offset - seg_length//2, y_center + seg_length),
             (x_offset + seg_length//2, y_center + seg_length)],
            # Bottom left
            [(x_offset - seg_length//2, y_center),
             (x_offset - seg_length//2, y_center + seg_length)],
            # Top left
            [(x_offset - seg_length//2, y_center - seg_length),
             (x_offset - seg_length//2, y_center)],
            # Middle
            [(x_offset - seg_length//2, y_center),
             (x_offset + seg_length//2, y_center)],
        ]

        for segment in segments:
            # Add slight random flicker to each segment
            flicker_variation = random.uniform(0.8, 1.0)
            seg_color = (
                int(segment_color_dim[0] * flicker_variation),
                int(segment_color_dim[1] * flicker_variation),
                int(segment_color_dim[2] * flicker_variation)
            )
            draw.line(segment[0] + segment[1], fill=seg_color, width=seg_thickness)

    # Add some scan line effects (very 90s CRT monitor feel)
    for y in range(0, height, 3):
        scan_alpha = int(20 * flicker)
        draw.line([(0, y), (width, y)], fill=(scan_alpha, scan_alpha, scan_alpha))

    # Add slight glow around the edges
    glow_color = (0, int(50 * flicker), 0)
    draw.rectangle([0, 0, width-1, height-1], outline=glow_color)
    draw.rectangle([1, 1, width-2, height-2], outline=glow_color)

    return img

def generate_counter_bg_gif(output_path, width=200, height=40, frames=10):
    """Generate the complete animated counter background GIF"""
    # Generate frames
    images = []
    for frame_num in range(frames):
        img = create_counter_frame(width, height, frame_num, frames)
        images.append(img)

    # Save as animated GIF
    images[0].save(
        output_path,
        save_all=True,
        append_images=images[1:],
        duration=200,  # 200ms per frame = 2 second loop
        loop=0,  # Infinite loop
        optimize=True
    )

    print(f"✅ Created counter background GIF: {output_path}")
    print(f"   Size: {width}x{height}, {frames} frames")

if __name__ == "__main__":
    output_file = "images/90s-assets/visitor-counter-bg.gif"
    generate_counter_bg_gif(output_file, width=200, height=40, frames=10)

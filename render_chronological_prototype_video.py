import os
import sys
import math
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import imageio_ffmpeg

FFMPEG_EXE = imageio_ffmpeg.get_ffmpeg_exe()
OUTPUT_MP4 = "Nourish_Network_Official_Prototype_Demo.mp4"
VOICEOVER_MP3 = "ordered_voiceover_final.mp3"
USER_LOGO_PATH = "assets/user_leaf_logo.png"

WIDTH = 1920
HEIGHT = 1080
FPS = 30
TOTAL_DURATION = 38.80
TOTAL_FRAMES = int(TOTAL_DURATION * FPS)

# Fonts
def get_font(size, bold=False):
    font_path = "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf"
    if not os.path.exists(font_path):
        font_path = "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf"
    return ImageFont.truetype(font_path, size)

FONT_HERO = get_font(52, bold=True)
FONT_SUBTITLE = get_font(23, bold=True)

# User's uploaded screenshots in STRICT chronological order:
SHOT_FILES = [
    "assets/seq_01_home.jpg",               # 0: Home Landing Page (Connecting Surplus Food)
    "assets/seq_02_signin.jpg",             # 1: Sign In Modal
    "assets/seq_03_signup_fssai.jpg",       # 2: Sign Up Modal (Food Seller & FSSAI Code)
    "assets/seq_04_seller_dash.jpg",        # 3: Seller's Dashboard (Tharun, Biryani, Active Batches)
    "assets/seq_05_seller_add_listing.png", # 4: Add Listing Form (Quick Presets, Timers)
    "assets/seq_06_buyer_dash.jpg",         # 5: Buyer's Dashboard (NGO Marketplace, Fresh Fruit Box)
    "assets/seq_07_buyer_cart.jpg",         # 6: Cart & Order Drawer (Checkout, Location, Phone)
    "assets/seq_08_order_placed.png",       # 7: Order Placed! Confirmation Modal
    "assets/seq_09_pickup_pass_qr.png",     # 8: Pickup Handover Pass (PIN 2313 & QR Code)
    "assets/seq_10_verify_handover.png",    # 9: Verify Food Handover PIN Entry Modal
    "assets/seq_11_admin_command.jpg",      # 10: Admin Operations & Compliance Command Center
]

# Load and prepare all images to 1920x1080
shots = []
for p in SHOT_FILES:
    if os.path.exists(p):
        raw = Image.open(p).convert("RGB")
        # Resize to fit 1920 width, keeping aspect ratio
        scale = 1920.0 / raw.width
        nh = int(raw.height * scale)
        scaled = raw.resize((1920, nh), Image.Resampling.LANCZOS)
        
        # Center in 1920x1080 canvas
        canvas = Image.new("RGB", (WIDTH, HEIGHT), (7, 11, 20))
        y_pos = (HEIGHT - nh) // 2
        canvas.paste(scaled, (0, y_pos))
        shots.append(canvas)
    else:
        print(f"Warning: {p} missing")
        shots.append(Image.new("RGB", (WIDTH, HEIGHT), (7, 11, 20)))

# Load user's leaf logo
user_logo = None
if os.path.exists(USER_LOGO_PATH):
    try:
        user_logo = Image.open(USER_LOGO_PATH).convert("RGBA")
    except Exception as e:
        print("User logo load error:", e)

# Timeline mapping in strict chronological user flow: (start_t, end_t, shot_idx, normal_caption)
TIMELINE = [
    ( 0.00,  3.60,  0, "Nourish Network connects surplus food directly to those in need."),
    ( 3.60,  5.75,  1, "Users authenticate with statutory FSSAI and DARPAN credentials."),
    ( 5.75,  7.91,  2, "Role-based verification ensures complete food safety compliance."),
    ( 7.91, 11.52,  3, "In the Seller Portal, kitchens track active surplus batches."),
    (11.52, 15.41,  4, "Chefs list meals in seconds with portion counts and expiry timers."),
    (15.41, 19.27,  5, "In the Buyer Portal, verified NGOs browse surplus meals."),
    (19.27, 22.87,  6, "Shelters claim portions into cart and confirm instant delivery."),
    (22.87, 24.84,  7, "Orders are confirmed instantly, notifying kitchens in real time."),
    (24.84, 26.81,  8, "An encrypted Pickup Pass generates a four-digit PIN and QR code."),
    (26.81, 30.65,  9, "Kitchens verify the PIN on-site for zero-dispute physical delivery."),
    (30.65, 35.45, 10, "The Admin Command Center tracks handovers and Section 135 CSR credits."),
    (35.45, 38.80, -1, "") # Leaf Logo Outro (Clean - No extra captions or clutter)
]

def render_logo_outro(t_rel, dur):
    # Pure, clean, minimalist brand card: ONLY the leaf logo and NOURISH NETWORK
    im = Image.new("RGB", (WIDTH, HEIGHT), (7, 11, 20))
    draw = ImageDraw.Draw(im)
    
    cx = WIDTH // 2
    cy = HEIGHT // 2 - 25
    
    # Logo badge
    badge_size = 150
    bx1 = cx - badge_size // 2
    by1 = cy - badge_size // 2 - 30
    bx2 = bx1 + badge_size
    by2 = by1 + badge_size
    
    # Elegant dark card with emerald border
    draw.rounded_rectangle([bx1, by1, bx2, by2], radius=34, fill=(5, 22, 16), outline=(16, 185, 129), width=3)
    
    # Paste leaf logo
    if user_logo:
        scaled = user_logo.resize((92, 100), Image.Resampling.LANCZOS)
        im.paste(scaled, (cx - 46, by1 + 25), scaled if scaled.mode == 'RGBA' else None)
    
    # "NOURISH NETWORK"
    title = "NOURISH NETWORK"
    t_box = FONT_HERO.getbbox(title)
    tw = t_box[2] - t_box[0]
    draw.text(((WIDTH - tw) // 2, by2 + 40), title, font=FONT_HERO, fill=(255, 255, 255))
    
    return im

def render_frame(frame_idx):
    t = frame_idx / FPS
    
    # Find active scene
    curr_segment = TIMELINE[-1]
    scene_idx = len(TIMELINE) - 1
    for idx, (st, et, shot_i, cap) in enumerate(TIMELINE):
        if st <= t < et:
            curr_segment = (st, et, shot_i, cap)
            scene_idx = idx
            break
            
    st, et, shot_i, cap = curr_segment
    scene_dur = et - st
    t_rel = t - st
    progress_scene = t_rel / scene_dur if scene_dur > 0 else 0
    
    # Final Outro Scene with Leaf Logo
    if shot_i == -1:
        im = render_logo_outro(t_rel, scene_dur)
    else:
        base_shot = shots[shot_i]
        
        # Smooth Ken Burns zoom (1.0 to 1.03)
        zoom = 1.0 + 0.03 * progress_scene
        zw = int(WIDTH * zoom)
        zh = int(HEIGHT * zoom)
        
        zoomed = base_shot.resize((zw, zh), Image.Resampling.LANCZOS)
        x_off = (zw - WIDTH) // 2
        y_off = (zh - HEIGHT) // 2
        im = zoomed.crop((x_off, y_off, x_off + WIDTH, y_off + HEIGHT))
        
        # Smooth Cross-dissolve into next scene during the last 0.35s
        time_left = et - t
        fade_time = 0.35
        if time_left < fade_time and scene_idx < len(TIMELINE) - 1:
            next_shot_idx = TIMELINE[scene_idx + 1][2]
            if next_shot_idx != -1:
                next_shot = shots[next_shot_idx]
                alpha = 1.0 - (time_left / fade_time)
                im = Image.blend(im, next_shot, alpha)
            else:
                next_shot = render_logo_outro(0, 3.4)
                alpha = 1.0 - (time_left / fade_time)
                im = Image.blend(im, next_shot, alpha)

    draw = ImageDraw.Draw(im)
    
    # ONLY draw captions during the screenshot walkthrough, NOT during the outro!
    if shot_i != -1 and cap:
        c_bbox = FONT_SUBTITLE.getbbox(cap)
        cw = c_bbox[2] - c_bbox[0] + 48
        ch = 44
        cx1 = (WIDTH - cw) // 2
        cy1 = 855  # Safe zone: leaves plenty of space above the floating dock at y = 980+
        
        # Clean subtle frosted glass backing
        draw.rounded_rectangle([cx1, cy1, cx1 + cw, cy1 + ch], radius=22, fill=(10, 16, 28), outline=(60, 75, 105), width=1)
        # Text with soft shadow
        draw.text((cx1 + 25, cy1 + 10), cap, font=FONT_SUBTITLE, fill=(0, 0, 0)) # subtle shadow
        draw.text((cx1 + 24, cy1 + 9), cap, font=FONT_SUBTITLE, fill=(255, 255, 255))
    
    # Progress Bar at the very bottom edge (thin 4px bar)
    prog_w = int((t / TOTAL_DURATION) * WIDTH)
    draw.rectangle([0, HEIGHT - 4, prog_w, HEIGHT], fill=(16, 185, 129))
    
    return im

def build_final_video():
    print(f"🎬 Rendering Official Prototype Video with Clean Minimal Outro...")
    cmd = [
        FFMPEG_EXE,
        "-y",
        "-f", "rawvideo",
        "-vcodec", "rawvideo",
        "-s", f"{WIDTH}x{HEIGHT}",
        "-pix_fmt", "rgb24",
        "-r", str(FPS),
        "-i", "-",
        "-i", VOICEOVER_MP3,
        "-c:v", "libx264",
        "-preset", "fast",
        "-crf", "18",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        OUTPUT_MP4
    ]
    
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    
    print(f"Rendering {TOTAL_FRAMES} frames ({TOTAL_DURATION}s @ {FPS}fps)...")
    for frame_idx in range(TOTAL_FRAMES):
        frame = render_frame(frame_idx)
        proc.stdin.write(frame.tobytes())
        if frame_idx % 150 == 0 or frame_idx == TOTAL_FRAMES - 1:
            pct = (frame_idx + 1) / TOTAL_FRAMES * 100
            print(f"  Frame {frame_idx + 1}/{TOTAL_FRAMES} ({pct:.1f}%)")
    
    proc.stdin.close()
    proc.wait()
    print(f"🎉 SUCCESS! Clean Outro Prototype Video saved to: {OUTPUT_MP4}")

if __name__ == "__main__":
    build_final_video()

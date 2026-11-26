import os
import sys
import math
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import imageio_ffmpeg

FFMPEG_EXE = imageio_ffmpeg.get_ffmpeg_exe()
OUTPUT_MP4 = "Nourish_Network_Official_Prototype_Demo.mp4"
VOICEOVER_MP3 = "official_user_voiceover.mp3"
USER_LOGO_PATH = "assets/user_leaf_logo.png"

WIDTH = 1920
HEIGHT = 1080
FPS = 30
TOTAL_DURATION = 39.1
TOTAL_FRAMES = int(TOTAL_DURATION * FPS)

# Fonts
def get_font(size, bold=False):
    font_path = "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf"
    if not os.path.exists(font_path):
        font_path = "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf"
    return ImageFont.truetype(font_path, size)

FONT_HERO = get_font(58, bold=True)
FONT_TITLE = get_font(36, bold=True)
FONT_BODY = get_font(22, bold=False)
FONT_BADGE = get_font(18, bold=True)
FONT_SUBTITLE = get_font(23, bold=True)

# User's uploaded screenshots in sequential narrative order:
SHOT_FILES = [
    "assets/user_shot_01_home.jpg",          # 0: Home Landing Page (0.0s - 3.5s)
    "assets/user_shot_03_signup_fssai.jpg",   # 1: Sign Up with FSSAI (3.5s - 6.6s)
    "assets/user_shot_04_seller_dash.jpg",    # 2: Seller Dashboard (6.6s - 10.3s)
    "assets/user_shot_05_add_listing.png",    # 3: List Surplus Form (10.3s - 14.1s)
    "assets/user_shot_06_buyer_dash.jpg",     # 4: Buyer Dashboard (14.1s - 17.5s)
    "assets/user_shot_07_cart_order.jpg",     # 5: Cart & Order Drawer (17.5s - 20.6s)
    "assets/user_shot_08_pickup_pass_qr.png", # 6: Pickup Pass PIN & QR (20.6s - 24.3s)
    "assets/user_shot_09_verify_handover.png",# 7: Verify Handover PIN (24.3s - 28.0s)
    "assets/user_shot_10_admin_command.jpg",  # 8: Admin Command Center (28.0s - 35.4s)
]

# Load and prepare all images to 1920x1080
shots = []
for p in SHOT_FILES:
    if os.path.exists(p):
        raw = Image.open(p).convert("RGB")
        # Resize to fill 1920 width, keeping aspect ratio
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

# Timeline mapping: (start_t, end_t, shot_idx, normal_caption)
TIMELINE = [
    (0.0, 3.5, 0, "Welcome to Nourish Network: a surplus food redistribution platform..."),
    (3.5, 6.6, 1, "...powered by three dedicated portals with role-based FSSAI verification."),
    (6.6, 10.3, 2, "In the Seller Portal, commercial kitchens view active surplus batches & stats."),
    (10.3, 14.1, 3, "Kitchens list fresh surplus meals with portion counts, pickup deadlines, & expiry timers."),
    (14.1, 17.5, 4, "In the Buyer Portal, verified NGOs browse available surplus meals across the network."),
    (17.5, 20.6, 5, "Shelters claim meals into their cart and confirm direct distribution orders."),
    (20.6, 24.3, 6, "Upon order confirmation, a Pickup Handover Pass generates a 4-Digit PIN & QR code."),
    (24.3, 28.0, 7, "The donor kitchen verifies the 4-digit PIN on-site for zero-dispute physical delivery."),
    (28.0, 35.4, 8, "Finally, the Admin Command Center tracks live handovers & Section 135 CSR credits."),
    (35.4, 39.1, -1, "Nourish Network: Turning surplus into sustenance.") # Leaf Logo Outro
]

def render_logo_outro(t_rel, dur):
    im = Image.new("RGB", (WIDTH, HEIGHT), (7, 11, 20))
    draw = ImageDraw.Draw(im)
    
    cx, cy = WIDTH // 2, HEIGHT // 2 - 40
    
    # Ambient glowing emerald halos
    for r in range(260, 60, -25):
        alpha = int((1.0 - (r / 260.0)) * 75)
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(16, 185, 129, alpha))
    
    # Rounded App Icon Badge with User's Leaf Logo
    badge_size = 150
    bx1, by1 = cx - badge_size // 2, cy - badge_size // 2 - 60
    bx2, by2 = bx1 + badge_size, by1 + badge_size
    draw.rounded_rectangle([bx1, by1, bx2, by2], radius=34, fill=(5, 21, 15), outline=(16, 185, 129), width=3)
    
    if user_logo:
        scaled = user_logo.resize((92, 100), Image.Resampling.LANCZOS)
        im.paste(scaled, (cx - 46, by1 + 25), scaled if scaled.mode == 'RGBA' else None)
    
    # Brand Typography
    title = "NOURISH NETWORK"
    t_box = FONT_HERO.getbbox(title)
    draw.text(((WIDTH - (t_box[2] - t_box[0])) // 2, by2 + 40), title, font=FONT_HERO, fill=(255, 255, 255))
    
    slogan = "TURNING SURPLUS INTO SUSTENANCE"
    s_box = FONT_TITLE.getbbox(slogan)
    draw.text(((WIDTH - (s_box[2] - s_box[0])) // 2, by2 + 120), slogan, font=FONT_TITLE, fill=(16, 185, 129))
    
    desc = "Live Production Prototype  •  Seller Portal  •  Buyer Portal  •  Admin Command Center"
    d_box = FONT_BODY.getbbox(desc)
    draw.text(((WIDTH - (d_box[2] - d_box[0])) // 2, by2 + 185), desc, font=FONT_BODY, fill=(148, 163, 184))
    
    # Tech Stack Pill
    tech = "Node.js  •  Express  •  PostgreSQL  •  Socket.IO  •  FSSAI Validated  •  Section 135 CSR Ready"
    draw.rounded_rectangle([WIDTH//2 - 460, by2 + 230, WIDTH//2 + 460, by2 + 280], radius=25, fill=(18, 28, 48), outline=(6, 182, 212), width=2)
    t_bbox = FONT_BADGE.getbbox(tech)
    draw.text(((WIDTH - (t_bbox[2] - t_bbox[0])) // 2, by2 + 242), tech, font=FONT_BADGE, fill=(6, 182, 212))
    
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
        
        # Smooth Ken Burns zoom (1.0 to 1.035)
        zoom = 1.0 + 0.035 * progress_scene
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
                next_shot = render_logo_outro(0, 3.7)
                alpha = 1.0 - (time_left / fade_time)
                im = Image.blend(im, next_shot, alpha)

    draw = ImageDraw.Draw(im)
    
    # NOTE: "LIVE PROTOTYPE SCREENSHOT" pill has been COMPLETELY REMOVED!
    
    # NORMAL CLEAN CAPTION (Positioned safely at y = 855, well ABOVE bottom dock at y = 980)
    # Allows the floating bottom dock navbar to be 100% visible and unblocked!
    c_bbox = FONT_SUBTITLE.getbbox(cap)
    cw = c_bbox[2] - c_bbox[0] + 48
    ch = 44
    cx1 = (WIDTH - cw) // 2
    cy1 = 855  # Safe zone: leaves plenty of space above the floating dock!
    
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
    print("🎬 Rendering Official Prototype Video using your uploaded screenshots...")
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
    print(f"🎉 SUCCESS! Official Prototype Video saved to: {OUTPUT_MP4}")

if __name__ == "__main__":
    build_final_video()

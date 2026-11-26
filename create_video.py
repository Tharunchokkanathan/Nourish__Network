import os
import sys
import math
import subprocess
import asyncio
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import edge_tts
import imageio_ffmpeg

# Paths
FFMPEG_EXE = imageio_ffmpeg.get_ffmpeg_exe()
OUTPUT_MP4 = "Nourish_Network_Presentation.mp4"
VOICEOVER_MP3 = "voiceover.mp3"
LOGO_PATH = "assets/nourish_network_logo.png"
RIT_LOGO_PATH = "assets/rit_logo.jpg"

WIDTH = 1920
HEIGHT = 1080
FPS = 30

# Colors
BG_DARK = (11, 15, 25)
BG_CARD = (20, 27, 45)
BORDER_COLOR = (45, 55, 78)
EMERALD = (16, 185, 129)
CYAN = (6, 182, 212)
AMBER = (245, 158, 11)
RED_ACCENT = (239, 68, 68)
WHITE = (255, 255, 255)
GRAY_TEXT = (148, 163, 184)
LIGHT_GRAY = (226, 232, 240)

# Fonts
def get_font(size, bold=False):
    font_path = "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf"
    if not os.path.exists(font_path):
        font_path = "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf"
    return ImageFont.truetype(font_path, size)

FONT_HERO = get_font(68, bold=True)
FONT_TITLE = get_font(46, bold=True)
FONT_CARD_TITLE = get_font(32, bold=True)
FONT_BODY = get_font(24, bold=False)
FONT_BODY_BOLD = get_font(24, bold=True)
FONT_SUBTITLE = get_font(22, bold=False)
FONT_BADGE = get_font(18, bold=True)
FONT_CAPTION = get_font(28, bold=True)

# Generate Voiceover
VOICE_SCRIPT = (
    "Every year, sixty-eight million tons of food is wasted in India, while millions go hungry. "
    "Meet Nourish Network: a real-time allocation engine connecting commercial kitchens directly with verified NGOs. "
    "We solve the trust deficit through 14-digit FSSAI validation, NITI Aayog DARPAN accreditation, and secure QR-code handshakes. "
    "Our B2B model provides ESG compliance analytics, empowering corporate giants to claim Section 135 CSR credits. "
    "Driving UN SDG 2 Zero Hunger and SDG 12 Responsible Consumption. "
    "Nourish Network: Turning surplus into sustenance."
)

async def generate_voiceover():
    print("🎙️ Generating professional neural voiceover...")
    c = edge_tts.Communicate(VOICE_SCRIPT, "en-US-ChristopherNeural", rate="+12%")
    await c.save(VOICEOVER_MP3)
    print("✅ Voiceover generated.")

# Scene Time Ranges (in seconds)
# Scene 1: 0.0s - 5.8s
# Scene 2: 5.8s - 12.5s
# Scene 3: 12.5s - 21.2s
# Scene 4: 21.2s - 29.3s
# Scene 5: 29.3s - 34.8s
# Scene 6: 34.8s - 38.5s
TOTAL_DURATION = 38.5
TOTAL_FRAMES = int(TOTAL_DURATION * FPS)

def get_scene_index(t):
    if t < 5.8:
        return 0, t, 5.8
    elif t < 12.5:
        return 1, t - 5.8, 12.5 - 5.8
    elif t < 21.2:
        return 2, t - 12.5, 21.2 - 12.5
    elif t < 29.3:
        return 3, t - 21.2, 29.3 - 21.2
    elif t < 34.8:
        return 4, t - 29.3, 34.8 - 29.3
    else:
        return 5, t - 34.8, 38.5 - 34.8

CAPTIONS = [
    "Every year, 68 million tons of food is wasted in India, while millions go hungry.",
    "Meet Nourish Network: real-time surplus allocation connecting kitchens to verified NGOs.",
    "Solving trust deficit: 14-digit FSSAI validation, NITI Aayog DARPAN, & QR handshakes.",
    "B2B ESG & CSR Compliance Analytics: Enabling corporate Section 135 CSR credits.",
    "Directly advancing UN SDG 2 (Zero Hunger) & SDG 12 (Responsible Consumption).",
    "Nourish Network: Turning Surplus into Sustenance."
]

# Load and prepare logos
logo_img = None
if os.path.exists(LOGO_PATH):
    try:
        logo_img = Image.open(LOGO_PATH).convert("RGBA")
    except Exception as e:
        print("Logo load error:", e)

rit_logo_img = None
if os.path.exists(RIT_LOGO_PATH):
    try:
        rit_logo_img = Image.open(RIT_LOGO_PATH).convert("RGBA")
    except Exception as e:
        print("RIT logo load error:", e)

def draw_pill(draw, box, fill, outline, text, text_color, font):
    draw.rounded_rectangle(box, radius=box[3]-box[1], fill=fill, outline=outline, width=2)
    bbox = font.getbbox(text)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    tx = (box[0] + box[2] - tw) // 2
    ty = (box[1] + box[3] - th) // 2 - 2
    draw.text((tx, ty), text, font=font, fill=text_color)

def draw_card(draw, box, title, subtitle, tag, tag_color, accent_color, bullet_points=[]):
    # Card Background
    draw.rounded_rectangle(box, radius=18, fill=BG_CARD, outline=BORDER_COLOR, width=2)
    # Accent top indicator bar
    draw.rounded_rectangle([box[0]+24, box[1], box[0]+120, box[1]+4], radius=2, fill=accent_color)
    
    # Tag
    if tag:
        tag_font = FONT_BADGE
        tbox = [box[0]+28, box[1]+24, box[0]+28 + tag_font.getbbox(tag)[2] + 20, box[1]+52]
        draw_pill(draw, tbox, (accent_color[0]//5, accent_color[1]//5, accent_color[2]//5), accent_color, tag, accent_color, tag_font)
    
    # Title
    draw.text((box[0]+28, box[1]+68), title, font=FONT_CARD_TITLE, fill=WHITE)
    if subtitle:
        draw.text((box[0]+28, box[1]+114), subtitle, font=FONT_SUBTITLE, fill=GRAY_TEXT)
    
    # Bullet points
    y = box[1] + 160
    for pt in bullet_points:
        draw.ellipse([box[0]+28, y+8, box[0]+38, y+18], fill=accent_color)
        draw.text((box[0]+48, y), pt, font=FONT_BODY, fill=LIGHT_GRAY)
        y += 42

def render_frame(frame_idx):
    t = frame_idx / FPS
    scene_idx, scene_t, scene_dur = get_scene_index(t)
    
    # Base Image
    im = Image.new("RGB", (WIDTH, HEIGHT), BG_DARK)
    draw = ImageDraw.Draw(im)
    
    # Faint Tech Grid
    grid_spacing = 80
    for x in range(0, WIDTH, grid_spacing):
        draw.line([(x, 0), (x, HEIGHT)], fill=(18, 24, 40), width=1)
    for y in range(0, HEIGHT, grid_spacing):
        draw.line([(0, y), (WIDTH, y)], fill=(18, 24, 40), width=1)
    
    # Top Header Bar
    draw.text((80, 48), "NOURISH NETWORK", font=FONT_CARD_TITLE, fill=EMERALD)
    draw.text((370, 56), "|   Real-Time Surplus Food Allocation Ecosystem", font=FONT_SUBTITLE, fill=GRAY_TEXT)
    
    # RIT Logo on top right
    if rit_logo_img:
        scaled_rit = rit_logo_img.resize((150, 60), Image.Resampling.LANCZOS)
        im.paste(scaled_rit, (WIDTH - 230, 40), scaled_rit if scaled_rit.mode == 'RGBA' else None)
    
    # Smooth Scene Transition factor (0 to 1)
    trans_in = min(1.0, scene_t / 0.4)  # 0.4s fade-in
    
    # ------------------ SCENE 0: CRISIS ------------------
    if scene_idx == 0:
        # Tag
        draw_pill(draw, [80, 140, 360, 180], (50, 20, 20), RED_ACCENT, "CRITICAL URBAN CHALLENGE", RED_ACCENT, FONT_BADGE)
        
        # Animated Waste Counter
        progress = min(1.0, scene_t / 3.0)
        eased_p = 1.0 - math.pow(1.0 - progress, 3)
        curr_tons = int(eased_p * 68000000)
        formatted_tons = f"{curr_tons:,}"
        
        draw.text((80, 210), formatted_tons, font=FONT_HERO, fill=AMBER)
        draw.text((80, 295), "TONS OF FOOD WASTED ANNUALLY IN INDIA", font=FONT_TITLE, fill=WHITE)
        draw.text((80, 355), "While over 194 million citizens experience chronic food insecurity.", font=FONT_BODY, fill=GRAY_TEXT)
        
        # 2 Visual Contrast Cards
        c1_x = int(80 + (1.0 - trans_in) * 50)
        draw_card(draw, [c1_x, 430, c1_x+840, 780], 
                  "Commercial Surplus Waste", 
                  "Hotels & Event Banquets", 
                  "LANDFILL DESTRUCTION", RED_ACCENT, RED_ACCENT,
                  ["Decomposes into potent Methane (CH4) gas", 
                   "Over ₹89,000 Crores in annual economic loss",
                   "Safe, fresh meals dumped due to lack of coordination"])
        
        c2_x = int(980 + (1.0 - trans_in) * 50)
        draw_card(draw, [c2_x, 430, c2_x+860, 780], 
                  "Urban Hunger Deficit", 
                  "Shelters, Orphanages & Communities", 
                  "HUMAN OPPORTUNITY", AMBER, AMBER,
                  ["Millions of individuals sleep hungry every night", 
                   "Shelters struggle with daily donor unpredictability",
                   "Zero digital link between hotels and local NGOs"])

    # ------------------ SCENE 1: THE SOLUTION ------------------
    elif scene_idx == 1:
        draw_pill(draw, [80, 140, 370, 180], (10, 45, 30), EMERALD, "THE REAL-TIME SOLUTION", EMERALD, FONT_BADGE)
        
        draw.text((80, 210), "NOURISH NETWORK PLATFORM", font=FONT_HERO, fill=WHITE)
        draw.text((80, 295), "Automated, Safe & Transparent Surplus Food Redistribution", font=FONT_TITLE, fill=CYAN)
        
        # 3 Connected Workflow Nodes
        card_w = 520
        gap = 80
        start_x = 80
        
        draw_card(draw, [start_x, 390, start_x+card_w, 790],
                  "1. Food Donors", "Commercial Kitchens", "LIST SURPLUS", CYAN, CYAN,
                  ["Hotels, Caterers & Restaurants",
                   "Input quantity & preparation time",
                   "Live FSSAI safety license check",
                   "Instant dispatch notification"])
        
        draw_card(draw, [start_x+card_w+gap, 390, start_x+2*card_w+gap, 790],
                  "2. Nourish Engine", "Sub-Second Routing", "REAL-TIME SYNC", EMERALD, EMERALD,
                  ["Express & Socket.IO server engine",
                   "Google Apps Script Port 443 mailer",
                   "Geo-aware NGO instant broadcast",
                   "< 15 minute claim coordination"])
        
        draw_card(draw, [start_x+2*(card_w+gap), 390, start_x+3*card_w+2*gap, 790],
                  "3. Verified NGOs", "Shelters & Feeding Centers", "SECURE CLAIM", AMBER, AMBER,
                  ["Accredited NITI Aayog NGOs",
                   "One-click claim from live dashboard",
                   "Assigned pickup arrival window",
                   "Direct delivery to beneficiaries"])
        
        # Pulse indicator connecting nodes
        pulse_x = int(start_x + card_w + (scene_t * 250) % (2 * card_w + 2 * gap))
        draw.ellipse([pulse_x-8, 580, pulse_x+8, 596], fill=EMERALD)

    # ------------------ SCENE 2: TRUST & SECURITY ------------------
    elif scene_idx == 2:
        draw_pill(draw, [80, 140, 440, 180], (10, 35, 50), CYAN, "TRIPLE-LAYER TRUST ARCHITECTURE", CYAN, FONT_BADGE)
        draw.text((80, 210), "Solving The Food Safety & Trust Deficit", font=FONT_HERO, fill=WHITE)
        draw.text((80, 295), "End-to-end verification protecting donors, volunteers, and beneficiaries.", font=FONT_BODY, fill=GRAY_TEXT)
        
        card_w = 540
        y_pos = 390
        
        # Card 1: FSSAI
        draw_card(draw, [80, y_pos, 80+card_w, y_pos+400],
                  "FSSAI Verification", "Food Safety Standards", "DONOR VETTING", EMERALD, EMERALD,
                  ["14-Digit FSSAI License validation",
                   "Decodes Type, State, Year & District",
                   "Eliminates uncertified food sources",
                   "Full adherence to FSSAI 2019 Rules"])
        
        # Card 2: DARPAN
        draw_card(draw, [690, y_pos, 690+card_w, y_pos+400],
                  "NITI Aayog DARPAN", "Accredited Charities", "NGO VETTING", CYAN, CYAN,
                  ["Government NGO-DARPAN ID check",
                   "Ensures legitimate non-profit status",
                   "Only verified NGOs receive surplus alerts",
                   "Blocks fraudulent intermediaries"])
        
        # Card 3: Handshake
        draw_card(draw, [1300, y_pos, 1300+card_w, y_pos+400],
                  "4-Digit OTP & QR Handshake", "Physical Verification", "ZERO DISPUTE", AMBER, AMBER,
                  ["Physical sensory check before receipt",
                   "In-app camera QR code scanner",
                   "Cryptographic order status update",
                   "Irreversible digital audit trail"])

    # ------------------ SCENE 3: BUSINESS VIABILITY ------------------
    elif scene_idx == 3:
        draw_pill(draw, [80, 140, 390, 180], (45, 35, 10), AMBER, "B2B BUSINESS VIABILITY", AMBER, FONT_BADGE)
        draw.text((80, 210), "B2B ESG & CSR Compliance Analytics", font=FONT_HERO, fill=WHITE)
        draw.text((80, 295), "Monetizing verified sustainability audit reports for enterprise hospitality.", font=FONT_BODY, fill=GRAY_TEXT)
        
        # Main Certificate / Audit Card
        draw_card(draw, [80, 380, 1080, 790],
                  "Automated Section 135 CSR Ledger", 
                  "Indian Companies Act 2013 Compliance", 
                  "LEGAL & TAX CREDITS", EMERALD, EMERALD,
                  ["Hotels must spend 2% net profit on CSR (Hunger / Environment)",
                   "Nourish Network generates tamper-proof, auditor-ready certificates",
                   "Real-time metrics: Total Meals Saved, Weight in Kg, CO2 Diverted",
                   "Recipient NGO DARPAN ID stamped on every transaction",
                   "Saves corporate enterprises millions in third-party auditing costs"])
        
        # Revenue Breakdown Card
        draw_card(draw, [1140, 380, 1840, 790],
                  "Commercial Revenue Streams", 
                  "Sustainable Growth Engine", 
                  "HIGH-MARGIN SAAS", CYAN, CYAN,
                  ["B2B Enterprise SaaS Subscription: Monthly / Annual plans",
                   "Green Hospitality Certifications (LEED & FSSAI Eat Right)",
                   "Branded ESG Impact Scorecards for hotel marketing",
                   "100% Free for all receiving NGOs and community shelters",
                   "Highly scalable across smart cities and tier-1 hubs"])

    # ------------------ SCENE 4: UN SDGS ------------------
    elif scene_idx == 4:
        draw_pill(draw, [80, 140, 420, 180], (10, 45, 30), EMERALD, "GLOBAL SUSTAINABILITY ALIGNMENT", EMERALD, FONT_BADGE)
        draw.text((80, 210), "United Nations Sustainable Development Goals", font=FONT_HERO, fill=WHITE)
        draw.text((80, 295), "Engineered to deliver measurable progress toward 2030 Global Targets.", font=FONT_BODY, fill=GRAY_TEXT)
        
        # SDG 2 Card (Gold)
        draw_card(draw, [80, 380, 920, 780],
                  "SDG 2: Zero Hunger", 
                  "Target 2.1 & 2.2 — End Hunger & Malnutrition", 
                  "UN SDG 2", (221, 166, 58), (221, 166, 58),
                  ["Directly routes edible surplus from banquets to hungry citizens",
                   "Focus on nutritious, fresh, cooked meals",
                   "Empowers grassroots community feeding networks",
                   "Drives food equity and dignity in urban centers"])
        
        # SDG 12 Card (Tangerine)
        draw_card(draw, [1000, 380, 1840, 780],
                  "SDG 12: Responsible Consumption", 
                  "Target 12.3 — Halve Global Food Waste by 2030", 
                  "UN SDG 12", (207, 141, 42), (207, 141, 42),
                  ["Prevents commercial surplus from ending up in toxic landfills",
                   "Mitigates municipal solid waste management pressure",
                   "Significant reduction in landfill methane greenhouse emissions",
                   "Circular economy model for the hospitality industry"])
        
        # Footer SDGs
        draw.text((80, 805), "Also supporting:  SDG 13 (Climate Action)  •  SDG 17 (Partnerships for the Goals)", font=FONT_BODY_BOLD, fill=GRAY_TEXT)

    # ------------------ SCENE 5: FINALE ------------------
    elif scene_idx == 5:
        # Center Logo
        if logo_img:
            scale_logo = logo_img.resize((180, 180), Image.Resampling.LANCZOS)
            im.paste(scale_logo, (WIDTH // 2 - 90, 210), scale_logo if scale_logo.mode == 'RGBA' else None)
        
        # Brand Name
        title_text = "NOURISH NETWORK"
        t_bbox = FONT_HERO.getbbox(title_text)
        draw.text(((WIDTH - (t_bbox[2]-t_bbox[0])) // 2, 420), title_text, font=FONT_HERO, fill=WHITE)
        
        slogan_text = "TURNING SURPLUS INTO SUSTENANCE"
        s_bbox = FONT_TITLE.getbbox(slogan_text)
        draw.text(((WIDTH - (s_bbox[2]-s_bbox[0])) // 2, 510), slogan_text, font=FONT_TITLE, fill=EMERALD)
        
        # Subtitle
        desc = "The Real-Time Digital Food Allocation Ecosystem"
        d_bbox = FONT_BODY.getbbox(desc)
        draw.text(((WIDTH - (d_bbox[2]-d_bbox[0])) // 2, 580), desc, font=FONT_BODY, fill=GRAY_TEXT)
        
        # Bottom Tech Stack Pill
        tech_text = "Node.js  •  Express  •  PostgreSQL  •  Socket.IO  •  FSSAI Validated  •  Section 135 CSR Ready"
        draw_pill(draw, [WIDTH//2 - 460, 640, WIDTH//2 + 460, 690], (20, 30, 50), CYAN, tech_text, CYAN, FONT_BADGE)

    # Dynamic Bottom Subtitle Bar
    caption_text = CAPTIONS[scene_idx]
    c_bbox = FONT_CAPTION.getbbox(caption_text)
    cw = c_bbox[2] - c_bbox[0] + 60
    ch = 56
    cx1 = (WIDTH - cw) // 2
    cy1 = HEIGHT - 140
    draw.rounded_rectangle([cx1, cy1, cx1 + cw, cy1 + ch], radius=28, fill=(15, 23, 42), outline=(51, 65, 85), width=2)
    draw.text((cx1 + 30, cy1 + 12), caption_text, font=FONT_CAPTION, fill=WHITE)
    
    # Progress Bar at bottom
    progress_w = int((t / TOTAL_DURATION) * WIDTH)
    draw.rectangle([0, HEIGHT - 8, progress_w, HEIGHT], fill=EMERALD)
    
    return im

def build_video():
    # 1. Generate Voiceover
    asyncio.run(generate_voiceover())
    
    # 2. Pipe frames to FFmpeg
    print("🎬 Rendering video frames and encoding with FFmpeg...")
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
    print(f"🎉 SUCCESS! Professional Presentation Video saved to: {OUTPUT_MP4}")

if __name__ == "__main__":
    build_video()

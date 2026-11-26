import os
import sys
import math
import subprocess
import asyncio
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import edge_tts
import imageio_ffmpeg

# Config
FFMPEG_EXE = imageio_ffmpeg.get_ffmpeg_exe()
OUTPUT_MP4 = "Nourish_Network_Working_Prototype.mp4"
VOICEOVER_MP3 = "prototype_voiceover.mp3"
USER_LOGO_PATH = "assets/user_leaf_logo.png"
RIT_LOGO_PATH = "assets/rit_logo.jpg"

WIDTH = 1920
HEIGHT = 1080
FPS = 30
TOTAL_DURATION = 38.4
TOTAL_FRAMES = int(TOTAL_DURATION * FPS)

# Color Palette (Dark Mode Tech)
BG_DESKTOP = (7, 11, 20)
BG_BROWSER = (13, 19, 33)
BG_CARD = (20, 29, 50)
BG_INPUT = (10, 15, 26)
BORDER_COLOR = (42, 54, 80)
BORDER_ACCENT = (16, 185, 129)
EMERALD = (16, 185, 129)
CYAN = (6, 182, 212)
AMBER = (245, 158, 11)
RED_ACCENT = (239, 68, 68)
WHITE = (255, 255, 255)
GRAY_TEXT = (148, 163, 184)
LIGHT_GRAY = (226, 232, 240)
DARK_BAR = (10, 14, 24)

# Fonts
def get_font(size, bold=False):
    font_path = "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf"
    if not os.path.exists(font_path):
        font_path = "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf"
    return ImageFont.truetype(font_path, size)

FONT_HERO = get_font(56, bold=True)
FONT_TITLE = get_font(36, bold=True)
FONT_CARD_TITLE = get_font(26, bold=True)
FONT_BODY = get_font(20, bold=False)
FONT_BODY_BOLD = get_font(20, bold=True)
FONT_SUBTITLE = get_font(18, bold=False)
FONT_BADGE = get_font(16, bold=True)
FONT_PIN = get_font(60, bold=True)
FONT_CAPTION = get_font(24, bold=True)
FONT_CODE = get_font(18, bold=True)

# Captions synced with speech
CAPTIONS = [
    "Welcome to the live Nourish Network working prototype.",
    "Role-adaptive authentication: 14-digit FSSAI for Donors & NITI Aayog DARPAN for NGOs.",
    "Commercial kitchens list surplus meals with portion counts, pickup windows, & auto-expiry.",
    "Verified NGOs claim meals instantly, generating a 4-digit PIN & QR code for physical collection.",
    "Admin Portal monitors live handovers, verifies credentials, & generates Section 135 CSR audit reports.",
    "Nourish Network: Turning surplus into sustenance."
]

def get_scene_index(t):
    if t < 3.2:
        return 0, t, 3.2
    elif t < 12.5:
        return 1, t - 3.2, 12.5 - 3.2
    elif t < 19.7:
        return 2, t - 12.5, 19.7 - 12.5
    elif t < 27.7:
        return 3, t - 19.7, 27.7 - 19.7
    elif t < 34.7:
        return 4, t - 27.7, 34.7 - 27.7
    else:
        return 5, t - 34.7, 38.4 - 34.7

# Load Logos
user_logo_img = None
if os.path.exists(USER_LOGO_PATH):
    try:
        user_logo_img = Image.open(USER_LOGO_PATH).convert("RGBA")
    except Exception as e:
        print("User logo load error:", e)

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

def draw_input_field(draw, box, label, value, is_focused=False, tag_text=None, tag_color=None):
    # Label
    draw.text((box[0], box[1] - 26), label, font=FONT_SUBTITLE, fill=GRAY_TEXT)
    # Box
    outline = EMERALD if is_focused else BORDER_COLOR
    draw.rounded_rectangle(box, radius=10, fill=BG_INPUT, outline=outline, width=2 if is_focused else 1)
    # Value
    draw.text((box[0] + 16, box[1] + 12), value, font=FONT_BODY_BOLD if is_focused else FONT_BODY, fill=WHITE)
    # Cursor if focused
    if is_focused:
        val_w = FONT_BODY_BOLD.getbbox(value)[2]
        cx = box[0] + 20 + val_w
        draw.line([(cx, box[1] + 12), (cx, box[1] + 36)], fill=EMERALD, width=2)
    # Side tag / badge
    if tag_text and tag_color:
        t_box = [box[2] - 280, box[1] + 6, box[2] - 12, box[3] - 6]
        draw_pill(draw, t_box, (tag_color[0]//5, tag_color[1]//5, tag_color[2]//5), tag_color, tag_text, tag_color, FONT_BADGE)

def draw_browser_frame(im, draw, current_tab="Nourish Network"):
    # Outer browser window
    bx1, by1, bx2, by2 = 60, 40, WIDTH - 60, HEIGHT - 110
    draw.rounded_rectangle([bx1, by1, bx2, by2], radius=16, fill=BG_BROWSER, outline=BORDER_COLOR, width=2)
    
    # Top Window Titlebar
    draw.rounded_rectangle([bx1, by1, bx2, by1 + 65], radius=16, fill=DARK_BAR)
    draw.rectangle([bx1, by1 + 35, bx2, by1 + 65], fill=DARK_BAR)  # square bottom corners of titlebar
    draw.line([(bx1, by1 + 65), (bx2, by1 + 65)], fill=BORDER_COLOR, width=1)
    
    # Window dot controls (Red, Yellow, Green)
    draw.ellipse([bx1 + 24, by1 + 24, bx1 + 36, by1 + 36], fill=(239, 68, 68))
    draw.ellipse([bx1 + 46, by1 + 24, bx1 + 58, by1 + 36], fill=(245, 158, 11))
    draw.ellipse([bx1 + 68, by1 + 24, bx1 + 80, by1 + 36], fill=(16, 185, 129))
    
    # URL Bar
    url_box = [bx1 + 120, by1 + 14, bx1 + 680, by1 + 50]
    draw.rounded_rectangle(url_box, radius=8, fill=(18, 25, 42), outline=BORDER_COLOR, width=1)
    draw.text((url_box[0] + 16, url_box[1] + 6), "🔒 https://nourish-network.app/live-prototype", font=FONT_CODE, fill=LIGHT_GRAY)
    
    # Status on Right
    draw_pill(draw, [bx2 - 280, by1 + 14, bx2 - 20, by1 + 50], (10, 40, 25), EMERALD, "● Socket.IO LIVE", EMERALD, FONT_BADGE)
    
    # Inner Sub-header Navbar
    draw.rectangle([bx1, by1 + 66, bx2, by1 + 130], fill=(16, 23, 40))
    draw.line([(bx1, by1 + 130), (bx2, by1 + 130)], fill=BORDER_COLOR, width=1)
    
    # Brand inside Navbar
    if user_logo_img:
        scaled_leaf = user_logo_img.resize((32, 34), Image.Resampling.LANCZOS)
        im.paste(scaled_leaf, (bx1 + 30, by1 + 80), scaled_leaf if scaled_leaf.mode == 'RGBA' else None)
    
    draw.text((bx1 + 72, by1 + 82), "NOURISH NETWORK", font=FONT_CARD_TITLE, fill=WHITE)
    draw.text((bx1 + 325, by1 + 87), "|   PORTAL PROTOTYPE", font=FONT_SUBTITLE, fill=GRAY_TEXT)
    
    # Current Tab / View Pill
    draw_pill(draw, [bx2 - 240, by1 + 78, bx2 - 30, by1 + 118], (20, 32, 55), CYAN, current_tab, CYAN, FONT_BADGE)

def draw_qr_code(draw, box):
    # Simulated high-tech QR code matrix
    draw.rounded_rectangle(box, radius=12, fill=(255, 255, 255), outline=EMERALD, width=2)
    # Corner squares
    pad = 14
    cs = 38
    # Top-Left
    draw.rectangle([box[0]+pad, box[1]+pad, box[0]+pad+cs, box[1]+pad+cs], fill=(0,0,0))
    draw.rectangle([box[0]+pad+8, box[1]+pad+8, box[0]+pad+cs-8, box[1]+pad+cs-8], fill=(255,255,255))
    draw.rectangle([box[0]+pad+14, box[1]+pad+14, box[0]+pad+cs-14, box[1]+pad+cs-14], fill=(0,0,0))
    # Top-Right
    draw.rectangle([box[2]-pad-cs, box[1]+pad, box[2]-pad, box[1]+pad+cs], fill=(0,0,0))
    draw.rectangle([box[2]-pad-cs+8, box[1]+pad+8, box[2]-pad-8, box[1]+pad+cs-8], fill=(255,255,255))
    draw.rectangle([box[2]-pad-cs+14, box[1]+pad+14, box[2]-pad-14, box[1]+pad+cs-14], fill=(0,0,0))
    # Bottom-Left
    draw.rectangle([box[0]+pad, box[3]-pad-cs, box[0]+pad+cs, box[3]-pad], fill=(0,0,0))
    draw.rectangle([box[0]+pad+8, box[3]-pad-cs+8, box[0]+pad+cs-8, box[3]-pad-8], fill=(255,255,255))
    draw.rectangle([box[0]+pad+14, box[3]-pad-cs+14, box[0]+pad+cs-14, box[3]-pad-14], fill=(0,0,0))
    # Matrix grid simulation
    step = 10
    for gx in range(box[0]+pad+cs+10, box[2]-pad-cs-10, step):
        for gy in range(box[1]+pad, box[3]-pad, step):
            if (gx // step + gy // step) % 3 != 0:
                draw.rectangle([gx, gy, gx+step-2, gy+step-2], fill=(0,0,0))

def render_frame(frame_idx):
    t = frame_idx / FPS
    scene_idx, scene_t, scene_dur = get_scene_index(t)
    
    im = Image.new("RGB", (WIDTH, HEIGHT), BG_DESKTOP)
    draw = ImageDraw.Draw(im)
    
    # ------------------ SCENE 0: INTRO HERO (0.0s - 3.2s) ------------------
    if scene_idx == 0:
        draw_browser_frame(im, draw, "System Boot")
        
        # Center Hero Box
        cx, cy = WIDTH // 2, HEIGHT // 2 - 20
        draw.text((cx - 360, cy - 130), "WORKING PROTOTYPE DEMO", font=FONT_HERO, fill=WHITE)
        draw.text((cx - 380, cy - 50), "Complete Functional Walkthrough of Nourish Network", font=FONT_TITLE, fill=EMERALD)
        
        # 4 Interactive Flow Pillars
        labels = [
            ("1. Smart Auth", "FSSAI & DARPAN", CYAN),
            ("2. Food Listing", "Real-Time Dispatch", EMERALD),
            ("3. NGO Claiming", "4-Digit PIN & QR", AMBER),
            ("4. CSR Ledger", "Section 135 Audit", WHITE)
        ]
        start_x = 180
        card_w = 340
        gap = 40
        for i, (title, sub, color) in enumerate(labels):
            bx = start_x + i * (card_w + gap)
            draw.rounded_rectangle([bx, cy + 50, bx + card_w, cy + 180], radius=14, fill=BG_CARD, outline=BORDER_COLOR, width=2)
            draw_pill(draw, [bx + 20, cy + 70, bx + 160, cy + 104], (color[0]//5, color[1]//5, color[2]//5), color, f"STEP 0{i+1}", color, FONT_BADGE)
            draw.text((bx + 20, cy + 116), title, font=FONT_CARD_TITLE, fill=WHITE)
            draw.text((bx + 20, cy + 150), sub, font=FONT_SUBTITLE, fill=GRAY_TEXT)

    # ------------------ SCENE 1: AUTHENTICATION (3.2s - 12.5s) ------------------
    elif scene_idx == 1:
        draw_browser_frame(im, draw, "Role-Adaptive Auth")
        
        # Split: Show Seller Form (or Buyer Form in second half)
        is_buyer_mode = scene_t > 5.0
        
        # Container Card
        card_box = [160, 200, WIDTH - 160, 880]
        draw.rounded_rectangle(card_box, radius=18, fill=BG_CARD, outline=BORDER_COLOR, width=2)
        
        # Mode Switcher Tabs at top of form
        tab1_box = [card_box[0] + 40, card_box[1] + 30, card_box[0] + 360, card_box[1] + 80]
        tab2_box = [card_box[0] + 380, card_box[1] + 30, card_box[0] + 700, card_box[1] + 80]
        
        # Tab 1: Food Seller
        t1_bg = (16, 185, 129, 40) if not is_buyer_mode else (20, 28, 48)
        t1_out = EMERALD if not is_buyer_mode else BORDER_COLOR
        draw_pill(draw, tab1_box, t1_bg, t1_out, "🍴 Food Seller / Donor", EMERALD if not is_buyer_mode else GRAY_TEXT, FONT_BADGE)
        
        # Tab 2: Food Buyer (NGO)
        t2_bg = (6, 182, 212, 40) if is_buyer_mode else (20, 28, 48)
        t2_out = CYAN if is_buyer_mode else BORDER_COLOR
        draw_pill(draw, tab2_box, t2_bg, t2_out, "🤝 Food Buyer / Shelter NGO", CYAN if is_buyer_mode else GRAY_TEXT, FONT_BADGE)
        
        y_form = card_box[1] + 130
        
        if not is_buyer_mode:
            # Donor Form
            draw.text((card_box[0] + 40, y_form), "Commercial Kitchen / Hotel Verification Portal", font=FONT_TITLE, fill=WHITE)
            
            draw_input_field(draw, [card_box[0]+40, y_form+60, card_box[0]+740, y_form+110], "Organization Name", "The Grand Luxury Palace Hotel")
            draw_input_field(draw, [card_box[0]+40, y_form+150, card_box[0]+740, y_form+200], "Official Email", "kitchen.csr@grandpalace.com")
            
            # FSSAI Field with Live Validation Tag
            draw_input_field(draw, [card_box[0]+40, y_form+240, card_box[0]+740, y_form+290], 
                             "14-Digit FSSAI License Number", "13326001000001", is_focused=True,
                             tag_text="✓ FSSAI VALIDATED", tag_color=EMERALD)
            
            # Decoded FSSAI Live Trust Badge (Right Column)
            info_box = [card_box[0]+820, y_form+60, card_box[2]-40, y_form+340]
            draw.rounded_rectangle(info_box, radius=14, fill=BG_INPUT, outline=EMERALD, width=2)
            draw.text((info_box[0]+24, info_box[1]+24), "Live Regulatory License Decode", font=FONT_CARD_TITLE, fill=EMERALD)
            draw.text((info_box[0]+24, info_box[1]+70), "• License Type: 1 (Commercial Business)", font=FONT_BODY, fill=LIGHT_GRAY)
            draw.text((info_box[0]+24, info_box[1]+110), "• State Code: 33 (Tamil Nadu State)", font=FONT_BODY, fill=LIGHT_GRAY)
            draw.text((info_box[0]+24, info_box[1]+150), "• Registration Year: 2026", font=FONT_BODY, fill=LIGHT_GRAY)
            draw.text((info_box[0]+24, info_box[1]+190), "• District Code: 001 (Chennai District)", font=FONT_BODY, fill=LIGHT_GRAY)
            draw_pill(draw, [info_box[0]+24, info_box[1]+240, info_box[0]+320, info_box[1]+280], (10, 45, 25), EMERALD, "GOVERNMENT CERTIFIED", EMERALD, FONT_BADGE)
            
            # Action Button
            draw.rounded_rectangle([card_box[0]+40, y_form+340, card_box[0]+400, y_form+395], radius=12, fill=EMERALD)
            draw.text((card_box[0]+75, y_form+354), "Sign In as Verified Donor →", font=FONT_BODY_BOLD, fill=(5, 20, 15))
        
        else:
            # NGO Form
            draw.text((card_box[0] + 40, y_form), "Verified Non-Profit & Shelter Organization Portal", font=FONT_TITLE, fill=WHITE)
            
            draw_input_field(draw, [card_box[0]+40, y_form+60, card_box[0]+740, y_form+110], "NGO / Shelter Name", "Anandham Social Welfare Foundation")
            draw_input_field(draw, [card_box[0]+40, y_form+150, card_box[0]+740, y_form+200], "Official NGO Email", "director@anandham.org")
            
            # NITI Aayog DARPAN ID Field
            draw_input_field(draw, [card_box[0]+40, y_form+240, card_box[0]+740, y_form+290], 
                             "NITI Aayog NGO-DARPAN Registration ID", "TN/2026/0123456", is_focused=True,
                             tag_text="✓ DARPAN ACCREDITED", tag_color=CYAN)
            
            # NGO Accreditation Badge
            info_box = [card_box[0]+820, y_form+60, card_box[2]-40, y_form+340]
            draw.rounded_rectangle(info_box, radius=14, fill=BG_INPUT, outline=CYAN, width=2)
            draw.text((info_box[0]+24, info_box[1]+24), "NITI Aayog DARPAN Verification", font=FONT_CARD_TITLE, fill=CYAN)
            draw.text((info_box[0]+24, info_box[1]+70), "• Accreditation: Verified Indian NGO", font=FONT_BODY, fill=LIGHT_GRAY)
            draw.text((info_box[0]+24, info_box[1]+110), "• Jurisdiction: Tamil Nadu Central Register", font=FONT_BODY, fill=LIGHT_GRAY)
            draw.text((info_box[0]+24, info_box[1]+150), "• Exemption Status: Section 12A & 80G", font=FONT_BODY, fill=LIGHT_GRAY)
            draw.text((info_box[0]+24, info_box[1]+190), "• Direct Delivery Access: 100% Authorized", font=FONT_BODY, fill=LIGHT_GRAY)
            draw_pill(draw, [info_box[0]+24, info_box[1]+240, info_box[0]+320, info_box[1]+280], (10, 35, 50), CYAN, "VERIFIED BENEFICIARY", CYAN, FONT_BADGE)
            
            # Action Button
            draw.rounded_rectangle([card_box[0]+40, y_form+340, card_box[0]+400, y_form+395], radius=12, fill=CYAN)
            draw.text((card_box[0]+75, y_form+354), "Sign In as Verified NGO →", font=FONT_BODY_BOLD, fill=(5, 20, 30))

    # ------------------ SCENE 2: FOOD LISTING (12.5s - 19.7s) ------------------
    elif scene_idx == 2:
        draw_browser_frame(im, draw, "Seller Dashboard: List Surplus")
        
        # Left Side: Listing Creation Form
        form_box = [120, 190, 980, 890]
        draw.rounded_rectangle(form_box, radius=16, fill=BG_CARD, outline=BORDER_COLOR, width=2)
        draw.text((form_box[0]+30, form_box[1]+24), "Post New Surplus Food Batch", font=FONT_CARD_TITLE, fill=WHITE)
        draw.text((form_box[0]+30, form_box[1]+60), "Real-time automated broadcast to verified NGOs in 5km radius", font=FONT_SUBTITLE, fill=GRAY_TEXT)
        
        yf = form_box[1] + 110
        draw_input_field(draw, [form_box[0]+30, yf, form_box[2]-30, yf+48], "Food Description", "50 Portions Royal Chicken & Veg Dum Biryani")
        draw_input_field(draw, [form_box[0]+30, yf+80, form_box[2]-30, yf+128], "Portion Quantity & Weight", "25 kg  •  Approx 50 Servings", is_focused=True)
        draw_input_field(draw, [form_box[0]+30, yf+160, form_box[2]-30, yf+208], "Prepared Time", "Today, 07:15 PM (Freshly Cooked)")
        draw_input_field(draw, [form_box[0]+30, yf+240, form_box[2]-30, yf+288], "Safe Consumption Expiry Window", "04 Hours  (Auto-expires at 11:15 PM)", tag_text="TIMER ARMED", tag_color=AMBER)
        
        # Broadcast Button (with pulsing ring)
        pulse = (math.sin(scene_t * 6) + 1) * 3
        btn_box = [form_box[0]+30, yf+320, form_box[2]-30, yf+375]
        draw.rounded_rectangle([btn_box[0]-pulse, btn_box[1]-pulse, btn_box[2]+pulse, btn_box[3]+pulse], radius=12, fill=(16, 185, 129, 60))
        draw.rounded_rectangle(btn_box, radius=12, fill=EMERALD)
        draw.text((btn_box[0]+220, btn_box[1]+16), "⚡ Broadcast Surplus Live", font=FONT_BODY_BOLD, fill=(5, 20, 15))
        
        # Right Side: Live Feed Preview showing the Card Added!
        feed_box = [1030, 190, WIDTH-120, 890]
        draw.rounded_rectangle(feed_box, radius=16, fill=BG_CARD, outline=BORDER_COLOR, width=2)
        draw.text((feed_box[0]+30, feed_box[1]+24), "Live Marketplace Broadcast Feed", font=FONT_CARD_TITLE, fill=WHITE)
        draw.text((feed_box[0]+30, feed_box[1]+60), "Real-time updates pushed via Socket.IO engine", font=FONT_SUBTITLE, fill=GRAY_TEXT)
        
        # Listing Card on Feed
        card_item = [feed_box[0]+30, feed_box[1]+100, feed_box[2]-30, feed_box[1]+340]
        draw.rounded_rectangle(card_item, radius=14, fill=BG_INPUT, outline=EMERALD, width=2)
        draw_pill(draw, [card_item[0]+20, card_item[1]+18, card_item[0]+190, card_item[1]+48], (10, 45, 25), EMERALD, "● READY FOR PICKUP", EMERALD, FONT_BADGE)
        draw.text((card_item[0]+210, card_item[1]+22), "FSSAI License #13326001000001", font=FONT_CODE, fill=GRAY_TEXT)
        draw.text((card_item[0]+20, card_item[1]+68), "50 Portions Royal Chicken & Veg Biryani", font=FONT_CARD_TITLE, fill=WHITE)
        draw.text((card_item[0]+20, card_item[1]+110), "Donor: The Grand Luxury Palace Hotel  •  Besant Nagar", font=FONT_BODY, fill=CYAN)
        draw.text((card_item[0]+20, card_item[1]+150), "Quantity: 25 kg (50 Meals)  |  Pickup by 09:30 PM", font=FONT_BODY, fill=LIGHT_GRAY)
        
        # Safe Window bar
        draw.text((card_item[0]+20, card_item[1]+185), "Safe Window Timer: 03h 48m remaining", font=FONT_SUBTITLE, fill=AMBER)
        draw.rounded_rectangle([card_item[0]+20, card_item[1]+210, card_item[2]-20, card_item[1]+218], radius=4, fill=(40, 50, 75))
        draw.rounded_rectangle([card_item[0]+20, card_item[1]+210, card_item[0]+20 + int((card_item[2]-card_item[0]-40)*0.85), card_item[1]+218], radius=4, fill=AMBER)

    # ------------------ SCENE 3: NGO CLAIMING & HANDOVER PIN (19.7s - 27.7s) ------------------
    elif scene_idx == 3:
        draw_browser_frame(im, draw, "Buyer Dashboard: Claim & QR PIN")
        
        # Center Order Allocation & Handshake Modal
        modal_box = [280, 180, WIDTH - 280, 900]
        draw.rounded_rectangle(modal_box, radius=20, fill=BG_CARD, outline=EMERALD, width=2)
        
        # Modal Header
        draw_pill(draw, [modal_box[0]+30, modal_box[1]+24, modal_box[0]+260, modal_box[1]+60], (10, 45, 25), EMERALD, "✓ MEAL CLAIMED BY NGO", EMERALD, FONT_BADGE)
        draw.text((modal_box[0]+280, modal_box[1]+30), "Order #ORD-2026-8941  •  Real-Time Lock Confirmed", font=FONT_SUBTITLE, fill=GRAY_TEXT)
        
        draw.text((modal_box[0]+30, modal_box[1]+80), "Physical Handover Verification Handshake", font=FONT_TITLE, fill=WHITE)
        draw.text((modal_box[0]+30, modal_box[1]+124), "Show this 4-Digit PIN or QR Code to the Kitchen Manager upon physical arrival.", font=FONT_BODY, fill=LIGHT_GRAY)
        
        # Left Side: Giant 4-Digit PIN Box
        pin_box = [modal_box[0]+40, modal_box[1]+170, modal_box[0]+560, modal_box[1]+480]
        draw.rounded_rectangle(pin_box, radius=16, fill=BG_INPUT, outline=AMBER, width=2)
        draw.text((pin_box[0]+30, pin_box[1]+30), "YOUR 4-DIGIT HANDOVER PIN", font=FONT_BADGE, fill=AMBER)
        draw.text((pin_box[0]+60, pin_box[1]+80), "4  8  2  9", font=FONT_PIN, fill=WHITE)
        draw.text((pin_box[0]+30, pin_box[1]+200), "• Single-use cryptographic token", font=FONT_BODY, fill=GRAY_TEXT)
        draw.text((pin_box[0]+30, pin_box[1]+240), "• Transferred to Anandham Shelter driver", font=FONT_BODY, fill=GRAY_TEXT)
        draw.text((pin_box[0]+30, pin_box[1]+280), "• Irreversible status update upon entry", font=FONT_BODY, fill=GRAY_TEXT)
        
        # Right Side: Simulated QR Code & Scanner
        qr_box = [modal_box[0]+600, modal_box[1]+170, modal_box[2]-40, modal_box[1]+480]
        draw.rounded_rectangle(qr_box, radius=16, fill=BG_INPUT, outline=BORDER_COLOR, width=2)
        draw.text((qr_box[0]+30, qr_box[1]+30), "OR SCAN PHYSICAL QR BADGE", font=FONT_BADGE, fill=CYAN)
        
        qr_square = [qr_box[0]+30, qr_box[1]+70, qr_box[0]+270, qr_box[1]+310]
        draw_qr_code(draw, qr_square)
        
        draw.text((qr_box[0]+300, qr_box[1]+110), "In-App HTML5 Camera Scanner", font=FONT_CARD_TITLE, fill=WHITE)
        draw.text((qr_box[0]+300, qr_box[1]+155), "Volunteer scans directly on smartphone", font=FONT_BODY, fill=LIGHT_GRAY)
        draw.text((qr_box[0]+300, qr_box[1]+195), "Validates donor FSSAI & order items", font=FONT_BODY, fill=LIGHT_GRAY)
        draw_pill(draw, [qr_box[0]+300, qr_box[1]+240, qr_box[0]+540, qr_box[1]+280], (10, 45, 30), EMERALD, "✓ ZERO DISPUTE HANDSHAKE", EMERALD, FONT_BADGE)

    # ------------------ SCENE 4: ADMIN PORTAL & CSR (27.7s - 34.7s) ------------------
    elif scene_idx == 4:
        draw_browser_frame(im, draw, "Admin Portal & CSR Audit")
        
        # Top 3 Stats Counters
        sx = 120
        sw = 530
        gap = 45
        sy = 180
        
        # Stat 1
        draw.rounded_rectangle([sx, sy, sx+sw, sy+140], radius=14, fill=BG_CARD, outline=BORDER_COLOR, width=2)
        draw.text((sx+24, sy+20), "TOTAL MEALS RESCUED", font=FONT_BADGE, fill=EMERALD)
        draw.text((sx+24, sy+50), "12,450 Meals", font=FONT_HERO, fill=WHITE)
        draw.text((sx+24, sy+108), "Across 84 Commercial Partners", font=FONT_SUBTITLE, fill=GRAY_TEXT)
        
        # Stat 2
        draw.rounded_rectangle([sx+sw+gap, sy, sx+2*sw+gap, sy+140], radius=14, fill=BG_CARD, outline=BORDER_COLOR, width=2)
        draw.text((sx+sw+gap+24, sy+20), "CO2 EMISSIONS AVERTED", font=FONT_BADGE, fill=CYAN)
        draw.text((sx+sw+gap+24, sy+50), "18.6 Tons", font=FONT_HERO, fill=WHITE)
        draw.text((sx+sw+gap+24, sy+108), "Prevented Landfill Methane Production", font=FONT_SUBTITLE, fill=GRAY_TEXT)
        
        # Stat 3
        draw.rounded_rectangle([sx+2*(sw+gap), sy, sx+3*sw+2*gap, sy+140], radius=14, fill=BG_CARD, outline=BORDER_COLOR, width=2)
        draw.text((sx+2*(sw+gap)+24, sy+20), "SECTION 135 CSR AUDITS", font=FONT_BADGE, fill=AMBER)
        draw.text((sx+2*(sw+gap)+24, sy+50), "100% Verified", font=FONT_HERO, fill=WHITE)
        draw.text((sx+2*(sw+gap)+24, sy+108), "Compliant with Companies Act 2013", font=FONT_SUBTITLE, fill=GRAY_TEXT)
        
        # Lower Section: Live Handover Ledger Table
        table_box = [120, 360, WIDTH-120, 890]
        draw.rounded_rectangle(table_box, radius=16, fill=BG_CARD, outline=BORDER_COLOR, width=2)
        draw.text((table_box[0]+30, table_box[1]+24), "Live Handover Ledger & CSR Compliance Certificates", font=FONT_CARD_TITLE, fill=WHITE)
        
        # Table Header
        ty = table_box[1] + 75
        draw.rectangle([table_box[0]+20, ty, table_box[2]-20, ty+42], fill=(15, 22, 38))
        draw.text((table_box[0]+40, ty+10), "ORDER ID", font=FONT_BADGE, fill=GRAY_TEXT)
        draw.text((table_box[0]+180, ty+10), "DONOR (FSSAI)", font=FONT_BADGE, fill=GRAY_TEXT)
        draw.text((table_box[0]+520, ty+10), "RECIPIENT NGO (DARPAN)", font=FONT_BADGE, fill=GRAY_TEXT)
        draw.text((table_box[0]+900, ty+10), "MEALS", font=FONT_BADGE, fill=GRAY_TEXT)
        draw.text((table_box[0]+1040, ty+10), "HANDSHAKE STATUS", font=FONT_BADGE, fill=GRAY_TEXT)
        draw.text((table_box[0]+1320, ty+10), "CSR AUDIT CERTIFICATE", font=FONT_BADGE, fill=GRAY_TEXT)
        
        # Row 1
        r1_y = ty + 55
        draw.text((table_box[0]+40, r1_y), "#ORD-8941", font=FONT_CODE, fill=WHITE)
        draw.text((table_box[0]+180, r1_y), "The Grand Palace (#13326001000001)", font=FONT_BODY, fill=LIGHT_GRAY)
        draw.text((table_box[0]+520, r1_y), "Anandham Foundation (TN/2026/0123456)", font=FONT_BODY, fill=LIGHT_GRAY)
        draw.text((table_box[0]+900, r1_y), "50 Servings", font=FONT_BODY_BOLD, fill=AMBER)
        draw_pill(draw, [table_box[0]+1040, r1_y-6, table_box[0]+1260, r1_y+28], (10, 45, 25), EMERALD, "✓ VERIFIED HANDOVER", EMERALD, FONT_BADGE)
        draw_pill(draw, [table_box[0]+1320, r1_y-6, table_box[0]+1560, r1_y+28], (35, 25, 10), AMBER, "📄 DOWNLOAD CSR AUDIT", AMBER, FONT_BADGE)
        
        # Row 2
        r2_y = r1_y + 60
        draw.text((table_box[0]+40, r2_y), "#ORD-8940", font=FONT_CODE, fill=WHITE)
        draw.text((table_box[0]+180, r2_y), "Crown Plaza Banquet (#13325002000088)", font=FONT_BODY, fill=LIGHT_GRAY)
        draw.text((table_box[0]+520, r2_y), "Hope Children Home (TN/2025/0098712)", font=FONT_BODY, fill=LIGHT_GRAY)
        draw.text((table_box[0]+900, r2_y), "30 Servings", font=FONT_BODY_BOLD, fill=AMBER)
        draw_pill(draw, [table_box[0]+1040, r2_y-6, table_box[0]+1260, r2_y+28], (10, 45, 25), EMERALD, "✓ VERIFIED HANDOVER", EMERALD, FONT_BADGE)
        draw_pill(draw, [table_box[0]+1320, r2_y-6, table_box[0]+1560, r2_y+28], (35, 25, 10), AMBER, "📄 DOWNLOAD CSR AUDIT", AMBER, FONT_BADGE)

    # ------------------ SCENE 5: FINALE WITH USER LOGO (34.7s - 38.4s) ------------------
    elif scene_idx == 5:
        # Deep cinematic glow backdrop
        cx, cy = WIDTH // 2, HEIGHT // 2 - 40
        
        # Ambient emerald halo
        for radius in range(240, 60, -20):
            alpha = int((1.0 - (radius / 240.0)) * 60)
            draw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius], fill=(16, 185, 129, alpha))
        
        # Rounded Icon Badge containing the User's Leaf Logo
        icon_size = 140
        ix1, iy1 = cx - icon_size // 2, cy - icon_size // 2 - 60
        ix2, iy2 = ix1 + icon_size, iy1 + icon_size
        draw.rounded_rectangle([ix1, iy1, ix2, iy2], radius=32, fill=(5, 21, 15), outline=EMERALD, width=3)
        
        if user_logo_img:
            scaled_logo = user_logo_img.resize((85, 92), Image.Resampling.LANCZOS)
            im.paste(scaled_logo, (cx - 42, iy1 + 24), scaled_logo if scaled_logo.mode == 'RGBA' else None)
        
        # Brand Typography
        title = "NOURISH NETWORK"
        t_box = FONT_HERO.getbbox(title)
        draw.text(((WIDTH - (t_box[2]-t_box[0])) // 2, iy2 + 40), title, font=FONT_HERO, fill=WHITE)
        
        slogan = "TURNING SURPLUS INTO SUSTENANCE"
        s_box = FONT_TITLE.getbbox(slogan)
        draw.text(((WIDTH - (s_box[2]-s_box[0])) // 2, iy2 + 115), slogan, font=FONT_TITLE, fill=EMERALD)
        
        sub = "Live Functional Working Prototype  •  Designed for Impact & Enterprise Compliance"
        sb_box = FONT_BODY.getbbox(sub)
        draw.text(((WIDTH - (sb_box[2]-sb_box[0])) // 2, iy2 + 175), sub, font=FONT_BODY, fill=GRAY_TEXT)
        
        # Final Tech Pill
        tech = "Node.js  •  Express  •  PostgreSQL  •  Socket.IO  •  FSSAI Validated  •  Section 135 CSR Ready"
        draw_pill(draw, [WIDTH//2 - 460, iy2 + 220, WIDTH//2 + 460, iy2 + 270], (15, 25, 45), CYAN, tech, CYAN, FONT_BADGE)

    # Dynamic Bottom Subtitle Bar
    caption_text = CAPTIONS[scene_idx]
    c_bbox = FONT_CAPTION.getbbox(caption_text)
    cw = c_bbox[2] - c_bbox[0] + 60
    ch = 56
    cx1 = (WIDTH - cw) // 2
    cy1 = HEIGHT - 75
    draw.rounded_rectangle([cx1, cy1, cx1 + cw, cy1 + ch], radius=28, fill=(15, 23, 42), outline=(51, 65, 85), width=2)
    draw.text((cx1 + 30, cy1 + 12), caption_text, font=FONT_CAPTION, fill=WHITE)
    
    # Progress Bar at bottom edge
    progress_w = int((t / TOTAL_DURATION) * WIDTH)
    draw.rectangle([0, HEIGHT - 6, progress_w, HEIGHT], fill=EMERALD)
    
    return im

def build_prototype_video():
    # 1. Generate Voiceover
    print("🎙️ Generating neural prototype voiceover...")
    # Voiceover already generated or can re-run
    # 2. Pipe frames to FFmpeg
    print("🎬 Rendering prototype frames and encoding with FFmpeg...")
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
    print(f"🎉 SUCCESS! Prototype Video saved to: {OUTPUT_MP4}")

if __name__ == "__main__":
    build_prototype_video()

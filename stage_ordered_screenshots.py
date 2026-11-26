import os
import shutil

src_dir = r"C:\Users\ARUN CHOKKANATHAN\.gemini\antigravity\brain\0cf5c6fd-7c0e-4e43-90be-4bc9f21a87ad\.user_uploaded"
dest_dir = r"assets"

mapping = {
    "media_1795449603147_fc231559.jpg": "seq_01_home.jpg",
    "media_1795449603143_449cc42c.jpg": "seq_02_signin.jpg",
    "media_1795449603123_c8dc617d.jpg": "seq_03_signup_fssai.jpg",
    "media_1795449603109_d2bc523a.jpg": "seq_04_seller_dash.jpg",
    "media_1795449603075_7c6fc17a.png": "seq_05_seller_add_listing.png",
    "media_1795449603124_ed9a45dd.jpg": "seq_06_buyer_dash.jpg",
    "media_1795449603113_e3c190cd.jpg": "seq_07_buyer_cart.jpg",
    "media_1795449603081_236504a0.png": "seq_08_order_placed.png",
    "media_1795449603080_15d21c75.png": "seq_09_pickup_pass_qr.png",
    "media_1795449603069_8bbbd4ea.png": "seq_10_verify_handover.png",
    "media_1795449603149_ded4a6e3.jpg": "seq_11_admin_command.jpg",
    "media_1795447355593_09ffbb84.png": "user_leaf_logo.png"
}

for src_name, dest_name in mapping.items():
    src_path = os.path.join(src_dir, src_name)
    dest_path = os.path.join(dest_dir, dest_name)
    if os.path.exists(src_path):
        shutil.copy2(src_path, dest_path)
        print(f"Copied {src_name} -> {dest_name}")
    else:
        print(f"ERROR: {src_path} not found!")

print("All screenshots staged in proper chronological order!")

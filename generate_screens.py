import os
import subprocess
from PIL import Image

EDGE_PATH = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
BASE_DIR = r"D:\ANTIGRAVITY files\NOURISH NETWORK"

def make_clean_html():
    with open(os.path.join(BASE_DIR, "index.html"), "r", encoding="utf-8") as f:
        idx_content = f.read()
    
    with open(os.path.join(BASE_DIR, "dashboard.html"), "r", encoding="utf-8") as f:
        dash_content = f.read()

    # 1. Screen 1: Home Landing Page
    s1 = idx_content.replace('id="page-boot-overlay" class="thinking-orb-overlay visible"', 'id="page-boot-overlay" style="display:none;"')
    with open("screen_1_home.html", "w", encoding="utf-8") as f:
        f.write(s1)

    # 2. Screen 2: Seller Auth with FSSAI Live Validation
    s2_inject = """
    <script>
    window.addEventListener('DOMContentLoaded', () => {
        const overlay = document.getElementById('page-boot-overlay');
        if (overlay) overlay.style.display = 'none';
        
        const modal = document.getElementById('authModal');
        if (modal) {
            modal.style.display = 'flex';
            modal.style.opacity = '1';
            modal.style.pointerEvents = 'auto';
            modal.classList.add('active');
        }
        
        const loginView = document.getElementById('loginViewContainer');
        const regView = document.getElementById('registerViewContainer');
        if (loginView) loginView.style.display = 'none';
        if (regView) {
            regView.style.display = 'block';
            regView.classList.add('active');
        }
        
        document.getElementById('regName').value = 'The Grand Luxury Palace Hotel';
        document.getElementById('regEmail').value = 'kitchen.csr@grandpalace.com';
        document.getElementById('regPassword').value = '••••••••••••';
        
        const fssaiWrap = document.getElementById('regFssaiWrap');
        const fssaiInp = document.getElementById('regFssai');
        const fssaiFb = document.getElementById('regFssaiFeedback');
        if (fssaiWrap) fssaiWrap.style.display = 'block';
        if (fssaiInp) {
            fssaiInp.value = '13326001000001';
            fssaiInp.style.borderColor = '#10b981';
            fssaiInp.style.boxShadow = '0 0 15px rgba(16, 185, 129, 0.4)';
        }
        if (fssaiFb) {
            fssaiFb.style.display = 'block';
            fssaiFb.style.background = 'rgba(16, 185, 129, 0.15)';
            fssaiFb.style.border = '1px solid #10b981';
            fssaiFb.style.color = '#10b981';
            fssaiFb.style.fontWeight = '600';
            fssaiFb.innerHTML = '<i class="fa-solid fa-shield-check"></i> <strong>✓ FSSAI Validated:</strong> Type 1 (Commercial Business) • State 33 (Tamil Nadu) • Year 2026 • District 001 (Chennai Central)';
        }
    });
    </script>
    """
    s2 = idx_content.replace('id="page-boot-overlay" class="thinking-orb-overlay visible"', 'id="page-boot-overlay" style="display:none;"')
    s2 = s2.replace('</body>', s2_inject + '</body>')
    with open("screen_2_auth_seller.html", "w", encoding="utf-8") as f:
        f.write(s2)

    # 3. Screen 3: NGO Auth with NITI Aayog DARPAN Live Validation
    s3_inject = """
    <script>
    window.addEventListener('DOMContentLoaded', () => {
        const overlay = document.getElementById('page-boot-overlay');
        if (overlay) overlay.style.display = 'none';
        
        const modal = document.getElementById('authModal');
        if (modal) {
            modal.style.display = 'flex';
            modal.style.opacity = '1';
            modal.style.pointerEvents = 'auto';
            modal.classList.add('active');
        }
        
        const loginView = document.getElementById('loginViewContainer');
        const regView = document.getElementById('registerViewContainer');
        if (loginView) loginView.style.display = 'none';
        if (regView) {
            regView.style.display = 'block';
            regView.classList.add('active');
        }
        
        const radios = document.getElementsByName('accountType');
        for(let r of radios) {
            if (r.value === 'ngo') {
                r.checked = true;
                r.parentElement.classList.add('selected');
            } else {
                r.checked = false;
                r.parentElement.classList.remove('selected');
            }
        }
        
        document.getElementById('regName').value = 'Anandham Social Welfare Shelter';
        document.getElementById('regEmail').value = 'director@anandham.org';
        document.getElementById('regPassword').value = '••••••••••••';
        
        const fssaiWrap = document.getElementById('regFssaiWrap');
        if (fssaiWrap) fssaiWrap.style.display = 'none';
        
        const darpanWrap = document.getElementById('regDarpanWrap');
        const darpanInp = document.getElementById('regDarpan');
        const darpanFb = document.getElementById('regDarpanFeedback');
        if (darpanWrap) darpanWrap.style.display = 'block';
        if (darpanInp) {
            darpanInp.value = 'TN/2026/0123456';
            darpanInp.style.borderColor = '#06b6d4';
            darpanInp.style.boxShadow = '0 0 15px rgba(6, 182, 212, 0.4)';
        }
        if (darpanFb) {
            darpanFb.style.display = 'block';
            darpanFb.style.background = 'rgba(6, 182, 212, 0.15)';
            darpanFb.style.border = '1px solid #06b6d4';
            darpanFb.style.color = '#06b6d4';
            darpanFb.style.fontWeight = '600';
            darpanFb.innerHTML = '<i class="fa-solid fa-landmark"></i> <strong>✓ NITI Aayog DARPAN Verified:</strong> Authorized Non-Profit Entity • State: Tamil Nadu • Year: 2026';
        }
    });
    </script>
    """
    s3 = idx_content.replace('id="page-boot-overlay" class="thinking-orb-overlay visible"', 'id="page-boot-overlay" style="display:none;"')
    s3 = s3.replace('</body>', s3_inject + '</body>')
    with open("screen_3_auth_ngo.html", "w", encoding="utf-8") as f:
        f.write(s3)

    # 4. Screen 4: Food Listing by Seller (Dashboard)
    s4_inject = """
    <script>
    window.addEventListener('DOMContentLoaded', () => {
        document.getElementById('userName').textContent = 'The Grand Luxury Palace Hotel';
        const badge = document.getElementById('userTypeBadge');
        if (badge) {
            badge.textContent = 'Verified Food Seller (FSSAI #13326001000001)';
            badge.style.background = 'rgba(16, 185, 129, 0.2)';
            badge.style.color = '#10b981';
            badge.style.border = '1px solid #10b981';
        }
        
        const vendorBox = document.getElementById('vendorActionBox');
        if (vendorBox) vendorBox.style.display = 'block';
        
        document.getElementById('foodDesc').value = '50 Trays Fresh Chicken & Veg Dum Biryani';
        document.getElementById('foodQty').value = '25 kg (Approx 50 Servings)';
        document.getElementById('pickupTime').value = 'Today by 9:30 PM (Freshly Cooked at 7:00 PM)';
        
        const feed = document.getElementById('listingsFeed');
        if (feed) {
            feed.innerHTML = `
                <div class="listing-card" style="background: rgba(20, 27, 45, 0.9); border: 2px solid #10b981; border-radius: 16px; padding: 24px; box-shadow: 0 10px 30px rgba(16,185,129,0.2);">
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;">
                        <span style="background: rgba(16,185,129,0.2); color: #10b981; border: 1px solid #10b981; padding: 4px 12px; border-radius: 20px; font-size: 0.8rem; font-weight: 700;">● READY FOR PICKUP</span>
                        <span style="color: #94a3b8; font-size: 0.85rem;">FSSAI #13326001000001</span>
                    </div>
                    <h3 style="color: #fff; font-size: 1.4rem; margin-bottom: 6px;">50 Trays Fresh Chicken & Veg Dum Biryani</h3>
                    <p style="color: #38bdf8; font-weight: 600; font-size: 0.95rem; margin-bottom: 8px;">Donor: The Grand Luxury Palace Hotel • Besant Nagar</p>
                    <p style="color: #e2e8f0; font-size: 0.9rem; margin-bottom: 14px;">Quantity: 25 kg • 50 Portions | Safe Expiry Window: 03h 45m</p>
                    <div style="display: flex; gap: 12px;">
                        <button class="btn btn-primary" style="background: #10b981; border: none; padding: 8px 18px; border-radius: 8px; font-weight: 700; color: #05150f;"><i class="fa-solid fa-paper-plane"></i> Broadcasted to 12 Verified NGOs</button>
                    </div>
                </div>
            `;
        }
    });
    </script>
    """
    s4 = dash_content.replace('</body>', s4_inject + '</body>')
    with open("screen_4_seller_listing.html", "w", encoding="utf-8") as f:
        f.write(s4)

    # 5. Screen 5: Buyer Marketplace & Cart Drawer Claim
    s5_inject = """
    <script>
    window.addEventListener('DOMContentLoaded', () => {
        const overlay = document.getElementById('page-boot-overlay');
        if (overlay) overlay.style.display = 'none';
        
        const cartDrawer = document.getElementById('cart-drawer');
        if (cartDrawer) {
            cartDrawer.classList.add('open');
            cartDrawer.style.transform = 'translateX(0)';
            cartDrawer.style.boxShadow = '-10px 0 40px rgba(0,0,0,0.8)';
        }
        
        const cartList = document.getElementById('cart-items-list');
        if (cartList) {
            cartList.innerHTML = `
                <div style="background: rgba(255,255,255,0.05); border: 1.5px solid #10b981; border-radius: 14px; padding: 16px; margin-bottom: 12px;">
                    <div style="display: flex; justify-content: space-between; align-items: flex-start;">
                        <div>
                            <h4 style="color: #fff; font-size: 1.05rem; margin-bottom: 4px;">50 Trays Fresh Dum Biryani</h4>
                            <p style="color: #38bdf8; font-size: 0.8rem;">The Grand Luxury Palace Hotel</p>
                            <p style="color: #94a3b8; font-size: 0.8rem; margin-top: 4px;">Quantity: 25 kg (50 Meals)</p>
                        </div>
                        <span style="background: rgba(16,185,129,0.2); color: #10b981; padding: 3px 8px; border-radius: 6px; font-size: 0.75rem; font-weight: 700;">FREE DONATION</span>
                    </div>
                </div>
            `;
        }
        
        const phone = document.getElementById('cart-buyer-phone');
        if (phone) phone.value = '+91 98765 43210 (Anandham Shelter Coordinator)';
        
        const addr = document.getElementById('cart-buyer-address');
        if (addr) addr.value = '12, Besant Nagar Community Shelter, Chennai';
        
        const confirmBtn = document.getElementById('confirm-claim');
        if (confirmBtn) {
            confirmBtn.style.background = 'linear-gradient(135deg, #10b981, #059669)';
            confirmBtn.style.color = '#04101A';
            confirmBtn.style.fontWeight = '800';
            confirmBtn.innerHTML = '<i class="fa-solid fa-lock"></i> Confirm Instant Surplus Allocation';
        }
    });
    </script>
    """
    s5 = idx_content.replace('id="page-boot-overlay" class="thinking-orb-overlay visible"', 'id="page-boot-overlay" style="display:none;"')
    s5 = s5.replace('</body>', s5_inject + '</body>')
    with open("screen_5_buyer_claim.html", "w", encoding="utf-8") as f:
        f.write(s5)

    # 6. Screen 6: Physical Handshake with 4-Digit PIN & QR Scanner
    s6_inject = """
    <script>
    window.addEventListener('DOMContentLoaded', () => {
        const overlay = document.getElementById('page-boot-overlay');
        if (overlay) overlay.style.display = 'none';
        
        // Create full overlay for verification handshake
        const handshakeModal = document.createElement('div');
        handshakeModal.style.position = 'fixed';
        handshakeModal.style.inset = '0';
        handshakeModal.style.background = 'rgba(7, 11, 20, 0.94)';
        handshakeModal.style.backdropFilter = 'blur(16px)';
        handshakeModal.style.display = 'flex';
        handshakeModal.style.alignItems = 'center';
        handshakeModal.style.justifyContent = 'center';
        handshakeModal.style.zIndex = '999999';
        
        handshakeModal.innerHTML = `
            <div style="width: 1000px; background: #141c30; border: 2px solid #10b981; border-radius: 24px; padding: 36px; box-shadow: 0 25px 60px rgba(0,0,0,0.8), 0 0 40px rgba(16,185,129,0.25);">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px;">
                    <div style="display: flex; align-items: center; gap: 12px;">
                        <span style="background: rgba(16,185,129,0.2); color: #10b981; border: 1.5px solid #10b981; padding: 6px 16px; border-radius: 20px; font-weight: 700; font-size: 0.85rem;">
                            ✓ MEAL ALLOCATED TO NGO
                        </span>
                        <span style="color: #94a3b8; font-size: 0.9rem;">Order #ORD-2026-8941 • Real-Time Lock Active</span>
                    </div>
                </div>
                <h2 style="color: #fff; font-size: 1.8rem; margin-bottom: 8px;">Physical Handover Verification Handshake</h2>
                <p style="color: #94a3b8; font-size: 1rem; margin-bottom: 28px;">Show this 4-Digit PIN or QR code to the kitchen manager at The Grand Palace Hotel upon physical arrival.</p>
                
                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 28px;">
                    <div style="background: #0b1120; border: 2px solid #f59e0b; border-radius: 18px; padding: 28px; text-align: center;">
                        <p style="color: #f59e0b; font-weight: 700; font-size: 0.9rem; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 12px;">Your 4-Digit Handover PIN</p>
                        <div style="font-size: 4.2rem; font-weight: 900; color: #ffffff; letter-spacing: 16px; margin-bottom: 16px; font-family: monospace;">4829</div>
                        <p style="color: #94a3b8; font-size: 0.85rem; line-height: 1.5;">Single-use cryptographic PIN • Transferred to Anandham Shelter driver • Irreversible status update</p>
                    </div>
                    
                    <div style="background: #0b1120; border: 1.5px solid rgba(255,255,255,0.12); border-radius: 18px; padding: 24px; display: flex; align-items: center; gap: 24px;">
                        <div style="width: 150px; height: 150px; background: #fff; border-radius: 12px; padding: 10px; display: flex; align-items: center; justify-content: center;">
                            <img src="https://api.qrserver.com/v1/create-qr-code/?size=150x150&data=NOURISH-ORDER-8941-PIN-4829" style="width: 130px; height: 130px;" alt="QR Code">
                        </div>
                        <div>
                            <h4 style="color: #fff; font-size: 1.2rem; margin-bottom: 6px;">HTML5 In-App QR Scanner</h4>
                            <p style="color: #38bdf8; font-size: 0.85rem; margin-bottom: 10px;">Scanned on volunteer smartphone camera</p>
                            <span style="background: rgba(16,185,129,0.2); color: #10b981; border: 1px solid #10b981; padding: 4px 10px; border-radius: 6px; font-size: 0.75rem; font-weight: 700;">✓ ZERO DISPUTE DELIVERY</span>
                        </div>
                    </div>
                </div>
            </div>
        `;
        document.body.appendChild(handshakeModal);
    });
    </script>
    """
    s6 = idx_content.replace('id="page-boot-overlay" class="thinking-orb-overlay visible"', 'id="page-boot-overlay" style="display:none;"')
    s6 = s6.replace('</body>', s6_inject + '</body>')
    with open("screen_6_handover_pin_qr.html", "w", encoding="utf-8") as f:
        f.write(s6)

    # 7. Screen 7: Admin Portal & CSR Audit Reports
    s7_inject = """
    <script>
    window.addEventListener('DOMContentLoaded', () => {
        document.getElementById('userName').textContent = 'Platform Administrator';
        const badge = document.getElementById('userTypeBadge');
        if (badge) {
            badge.textContent = 'Central Compliance & Audit Controller';
            badge.style.background = 'rgba(245, 158, 11, 0.2)';
            badge.style.color = '#f59e0b';
            badge.style.border = '1px solid #f59e0b';
        }
        
        const analytics = document.getElementById('analyticsDashboard');
        if (analytics) {
            analytics.style.display = 'block';
            document.getElementById('totalMealsStat').textContent = '12,450 Meals';
            document.getElementById('co2OffsetStat').textContent = '18.6 Tons CO2';
        }
        
        const feed = document.getElementById('listingsFeed');
        if (feed) {
            feed.innerHTML = `
                <div style="background: #141c30; border: 1px solid rgba(255,255,255,0.12); border-radius: 16px; padding: 24px; width: 100%;">
                    <h3 style="color: #fff; font-size: 1.3rem; margin-bottom: 16px;">Live Handover Ledger & Corporate Section 135 CSR Certificates</h3>
                    <table style="width: 100%; border-collapse: collapse; text-align: left; font-size: 0.9rem;">
                        <thead>
                            <tr style="border-bottom: 1px solid rgba(255,255,255,0.1); color: #94a3b8;">
                                <th style="padding: 10px;">ORDER ID</th>
                                <th style="padding: 10px;">DONOR (FSSAI)</th>
                                <th style="padding: 10px;">RECIPIENT NGO (DARPAN)</th>
                                <th style="padding: 10px;">MEALS</th>
                                <th style="padding: 10px;">HANDSHAKE</th>
                                <th style="padding: 10px;">CSR AUDIT LEDGER</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr style="border-bottom: 1px solid rgba(255,255,255,0.06); color: #fff;">
                                <td style="padding: 14px 10px; font-family: monospace; color: #38bdf8;">#ORD-8941</td>
                                <td style="padding: 14px 10px;">The Grand Palace (#13326001000001)</td>
                                <td style="padding: 14px 10px;">Anandham Shelter (TN/2026/0123456)</td>
                                <td style="padding: 14px 10px; font-weight: 700; color: #f59e0b;">50 Servings</td>
                                <td style="padding: 14px 10px;"><span style="background: rgba(16,185,129,0.2); color: #10b981; border: 1px solid #10b981; padding: 3px 8px; border-radius: 6px; font-size: 0.75rem; font-weight: 700;">✓ PIN 4829 VERIFIED</span></td>
                                <td style="padding: 14px 10px;"><button style="background: rgba(245,158,11,0.2); border: 1px solid #f59e0b; color: #f59e0b; padding: 4px 12px; border-radius: 6px; font-size: 0.8rem; font-weight: 700; cursor: pointer;"><i class="fa-solid fa-file-pdf"></i> Download CSR Audit</button></td>
                            </tr>
                            <tr style="color: #fff;">
                                <td style="padding: 14px 10px; font-family: monospace; color: #38bdf8;">#ORD-8940</td>
                                <td style="padding: 14px 10px;">Crown Plaza Banquet (#13325002000088)</td>
                                <td style="padding: 14px 10px;">Hope Home (TN/2025/0098712)</td>
                                <td style="padding: 14px 10px; font-weight: 700; color: #f59e0b;">30 Servings</td>
                                <td style="padding: 14px 10px;"><span style="background: rgba(16,185,129,0.2); color: #10b981; border: 1px solid #10b981; padding: 3px 8px; border-radius: 6px; font-size: 0.75rem; font-weight: 700;">✓ PIN 3192 VERIFIED</span></td>
                                <td style="padding: 14px 10px;"><button style="background: rgba(245,158,11,0.2); border: 1px solid #f59e0b; color: #f59e0b; padding: 4px 12px; border-radius: 6px; font-size: 0.8rem; font-weight: 700; cursor: pointer;"><i class="fa-solid fa-file-pdf"></i> Download CSR Audit</button></td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            `;
        }
    });
    </script>
    """
    s7 = dash_content.replace('</body>', s7_inject + '</body>')
    with open("screen_7_admin_csr.html", "w", encoding="utf-8") as f:
        f.write(s7)

    print("HTML screens generated successfully!")

def capture_all():
    screens = [
        ("screen_1_home.html", "assets/shot_1_home.png"),
        ("screen_2_auth_seller.html", "assets/shot_2_auth_seller.png"),
        ("screen_3_auth_ngo.html", "assets/shot_3_auth_ngo.png"),
        ("screen_4_seller_listing.html", "assets/shot_4_seller_listing.png"),
        ("screen_5_buyer_claim.html", "assets/shot_5_buyer_claim.png"),
        ("screen_6_handover_pin_qr.html", "assets/shot_6_handover_pin_qr.png"),
        ("screen_7_admin_csr.html", "assets/shot_7_admin_csr.png"),
    ]
    
    for h, p in screens:
        abs_h = os.path.abspath(h)
        abs_p = os.path.abspath(p)
        file_url = "file:///" + abs_h.replace("\\", "/")
        cmd = [
            EDGE_PATH,
            "--headless=new",
            f"--screenshot={abs_p}",
            "--window-size=1920,1080",
            "--hide-scrollbars",
            "--virtual-time-budget=3000",
            file_url
        ]
        subprocess.run(cmd, check=True)
        print(f"Captured real screenshot: {p} ({os.path.getsize(abs_p):,} bytes)")

if __name__ == "__main__":
    make_clean_html()
    capture_all()

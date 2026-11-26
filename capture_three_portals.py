import os
import subprocess
from PIL import Image

EDGE_PATH = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
BASE_DIR = r"D:\ANTIGRAVITY files\NOURISH NETWORK"

def generate_and_capture_portals():
    with open(os.path.join(BASE_DIR, "index.html"), "r", encoding="utf-8") as f:
        idx_content = f.read()

    # 1. Landing Screen (Overview of Nourish Network)
    # Ensure no boot overlay and show the real landing hero
    s1 = idx_content.replace('id="page-boot-overlay" class="thinking-orb-overlay visible"', 'id="page-boot-overlay" style="display:none;"')
    with open("portal_screen_1_home.html", "w", encoding="utf-8") as f:
        f.write(s1)

    # 2. Portal 1: SELLER PORTAL (Food Donor / Commercial Kitchen)
    # Injects state for Seller Portal with Grand Palace Hotel, FSSAI badge, and surplus post form
    s2_inject = """
    <script>
    window.addEventListener('DOMContentLoaded', () => {
        const overlay = document.getElementById('page-boot-overlay');
        if (overlay) overlay.style.display = 'none';

        const home = document.getElementById('home-portal');
        if (home) home.style.display = 'none';

        const root = document.getElementById('nn-portals-root');
        if (root) {
            root.style.display = 'block';
            root.innerHTML = `
                <div class="portal-wrapper" style="padding-top: 80px; min-height: 100vh; background: #070B14; color: #fff;">
                    <div style="max-width: 1300px; margin: 0 auto; padding: 1.5rem 2rem 5rem;">
                        
                        <!-- Portal Top Header -->
                        <div style="display: flex; justify-content: space-between; align-items: center; background: rgba(18,26,47,0.85); border: 1.5px solid rgba(255,255,255,0.1); border-radius: 20px; padding: 20px 28px; margin-bottom: 24px; backdrop-filter: blur(20px);">
                            <div style="display: flex; align-items: center; gap: 16px;">
                                <div style="width: 48px; height: 48px; border-radius: 14px; background: rgba(16,185,129,0.15); border: 1.5px solid #10b981; display: flex; align-items: center; justify-content: center; font-size: 1.4rem; color: #10b981;">
                                    <i class="fa-solid fa-shop"></i>
                                </div>
                                <div>
                                    <div style="display: flex; align-items: center; gap: 10px;">
                                        <h2 style="font-size: 1.4rem; font-weight: 800; color: #fff; margin: 0;">SELLER PORTAL</h2>
                                        <span style="background: rgba(16,185,129,0.2); color: #10b981; border: 1px solid #10b981; padding: 4px 12px; border-radius: 20px; font-size: 0.75rem; font-weight: 700;">● PORTAL 01: FOOD DONOR</span>
                                    </div>
                                    <p style="color: #94a3b8; font-size: 0.85rem; margin-top: 4px;">Commercial Kitchen: <strong>The Grand Luxury Palace Hotel</strong> &bull; <span style="color: #38bdf8;"><i class="fa-solid fa-shield-halved"></i> FSSAI #13326001000001 (Verified Commercial)</span></p>
                                </div>
                            </div>
                            <div style="display: flex; gap: 16px;">
                                <div style="background: rgba(255,255,255,0.04); border: 1px solid rgba(255,255,255,0.08); padding: 8px 16px; border-radius: 12px; text-align: center;">
                                    <div style="font-size: 1.2rem; font-weight: 800; color: #10b981;">1,250</div>
                                    <div style="font-size: 0.7rem; color: #94a3b8; text-transform: uppercase;">Meals Shared</div>
                                </div>
                                <div style="background: rgba(255,255,255,0.04); border: 1px solid rgba(255,255,255,0.08); padding: 8px 16px; border-radius: 12px; text-align: center;">
                                    <div style="font-size: 1.2rem; font-weight: 800; color: #38bdf8;">1.87 Tons</div>
                                    <div style="font-size: 0.7rem; color: #94a3b8; text-transform: uppercase;">CO2 Abated</div>
                                </div>
                            </div>
                        </div>

                        <!-- 2-Column Portal Layout -->
                        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 24px;">
                            
                            <!-- Post Surplus Food Form -->
                            <div style="background: rgba(18,26,47,0.75); border: 1.5px solid rgba(255,255,255,0.1); border-radius: 20px; padding: 24px; backdrop-filter: blur(16px);">
                                <h3 style="font-size: 1.15rem; font-weight: 700; color: #fff; margin-bottom: 6px;"><i class="fa-solid fa-utensils" style="color: #10b981;"></i> List Fresh Surplus Meal</h3>
                                <p style="font-size: 0.82rem; color: #94a3b8; margin-bottom: 20px;">Instantly dispatches notification to accredited NGOs in 5km radius</p>
                                
                                <div style="margin-bottom: 14px;">
                                    <label style="font-size: 0.8rem; color: #94a3b8; display: block; margin-bottom: 6px;">Food Description</label>
                                    <input type="text" value="50 Trays Fresh Chicken & Veg Dum Biryani" style="width: 100%; background: #0b1120; border: 1.5px solid #10b981; border-radius: 10px; padding: 10px 14px; color: #fff; font-size: 0.9rem;" readonly>
                                </div>
                                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-bottom: 14px;">
                                    <div>
                                        <label style="font-size: 0.8rem; color: #94a3b8; display: block; margin-bottom: 6px;">Quantity / Portions</label>
                                        <input type="text" value="25 kg (50 Portions)" style="width: 100%; background: #0b1120; border: 1px solid rgba(255,255,255,0.15); border-radius: 10px; padding: 10px 14px; color: #fff; font-size: 0.9rem;" readonly>
                                    </div>
                                    <div>
                                        <label style="font-size: 0.8rem; color: #94a3b8; display: block; margin-bottom: 6px;">Pickup Deadline</label>
                                        <input type="text" value="Today by 09:30 PM" style="width: 100%; background: #0b1120; border: 1px solid rgba(255,255,255,0.15); border-radius: 10px; padding: 10px 14px; color: #fff; font-size: 0.9rem;" readonly>
                                    </div>
                                </div>
                                <div style="margin-bottom: 20px;">
                                    <label style="font-size: 0.8rem; color: #94a3b8; display: block; margin-bottom: 6px;">Safe Consumption Timer</label>
                                    <div style="background: #0b1120; border: 1px solid rgba(245,158,11,0.4); border-radius: 10px; padding: 10px 14px; display: flex; justify-content: space-between; align-items: center;">
                                        <span style="font-size: 0.85rem; color: #f59e0b;"><i class="fa-solid fa-clock"></i> Auto-Expiry Countdown Armed</span>
                                        <span style="background: rgba(245,158,11,0.2); color: #f59e0b; padding: 2px 8px; border-radius: 6px; font-weight: 700; font-size: 0.8rem;">03h 48m left</span>
                                    </div>
                                </div>
                                <button style="width: 100%; background: linear-gradient(135deg, #10b981, #059669); border: none; padding: 12px; border-radius: 10px; font-weight: 700; color: #05150f; font-size: 0.95rem; cursor: pointer; box-shadow: 0 0 20px rgba(16,185,129,0.3);">
                                    <i class="fa-solid fa-paper-plane"></i> Broadcast Surplus to Nearby NGOs &rarr;
                                </button>
                            </div>

                            <!-- Active Batches on Live Marketplace -->
                            <div style="background: rgba(18,26,47,0.75); border: 1.5px solid rgba(255,255,255,0.1); border-radius: 20px; padding: 24px; backdrop-filter: blur(16px);">
                                <h3 style="font-size: 1.15rem; font-weight: 700; color: #fff; margin-bottom: 6px;"><i class="fa-solid fa-signal" style="color: #38bdf8;"></i> Active Surplus Batches</h3>
                                <p style="font-size: 0.82rem; color: #94a3b8; margin-bottom: 20px;">Live status visible to accredited community buyers</p>
                                
                                <div style="background: #0b1120; border: 1.5px solid #10b981; border-radius: 14px; padding: 18px; margin-bottom: 14px;">
                                    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
                                        <span style="background: rgba(16,185,129,0.2); color: #10b981; border: 1px solid #10b981; padding: 3px 10px; border-radius: 12px; font-size: 0.75rem; font-weight: 700;">● READY FOR PICKUP</span>
                                        <span style="font-size: 0.75rem; color: #94a3b8;">Batch #B-8941</span>
                                    </div>
                                    <h4 style="font-size: 1.1rem; color: #fff; margin-bottom: 4px;">50 Trays Fresh Chicken & Veg Dum Biryani</h4>
                                    <p style="color: #94a3b8; font-size: 0.8rem; margin-bottom: 12px;">Portions: 50 Servings &bull; Safe Window: 3h 48m &bull; Location: Besant Nagar Kitchen</p>
                                    <div style="display: flex; justify-content: space-between; align-items: center; border-top: 1px solid rgba(255,255,255,0.08); padding-top: 10px;">
                                        <span style="color: #38bdf8; font-size: 0.8rem;"><i class="fa-solid fa-truck"></i> Awaiting NGO Claim</span>
                                        <span style="background: rgba(255,255,255,0.06); padding: 4px 8px; border-radius: 6px; font-size: 0.75rem; color: #e2e8f0;">FSSAI Compliant</span>
                                    </div>
                                </div>
                            </div>

                        </div>
                    </div>
                </div>
            `;
        }
    });
    </script>
    """
    s2 = idx_content.replace('id="page-boot-overlay" class="thinking-orb-overlay visible"', 'id="page-boot-overlay" style="display:none;"')
    s2 = s2.replace('</body>', s2_inject + '</body>')
    with open("portal_screen_2_seller.html", "w", encoding="utf-8") as f:
        f.write(s2)

    # 3. Portal 2: BUYER PORTAL (NGO / Shelter Food Exchange)
    # Shows NGO Exchange Grid with Claim button and 4-Digit PIN & QR Handshake
    s3_inject = """
    <script>
    window.addEventListener('DOMContentLoaded', () => {
        const overlay = document.getElementById('page-boot-overlay');
        if (overlay) overlay.style.display = 'none';

        const home = document.getElementById('home-portal');
        if (home) home.style.display = 'none';

        const root = document.getElementById('nn-portals-root');
        if (root) {
            root.style.display = 'block';
            root.innerHTML = `
                <div class="portal-wrapper" style="padding-top: 80px; min-height: 100vh; background: #070B14; color: #fff;">
                    <div style="max-width: 1300px; margin: 0 auto; padding: 1.5rem 2rem 5rem;">
                        
                        <!-- Portal Top Header -->
                        <div style="display: flex; justify-content: space-between; align-items: center; background: rgba(18,26,47,0.85); border: 1.5px solid rgba(255,255,255,0.1); border-radius: 20px; padding: 20px 28px; margin-bottom: 24px; backdrop-filter: blur(20px);">
                            <div style="display: flex; align-items: center; gap: 16px;">
                                <div style="width: 48px; height: 48px; border-radius: 14px; background: rgba(6,182,212,0.15); border: 1.5px solid #06b6d4; display: flex; align-items: center; justify-content: center; font-size: 1.4rem; color: #06b6d4;">
                                    <i class="fa-solid fa-hand-holding-heart"></i>
                                </div>
                                <div>
                                    <div style="display: flex; align-items: center; gap: 10px;">
                                        <h2 style="font-size: 1.4rem; font-weight: 800; color: #fff; margin: 0;">BUYER PORTAL</h2>
                                        <span style="background: rgba(6,182,212,0.2); color: #06b6d4; border: 1px solid #06b6d4; padding: 4px 12px; border-radius: 20px; font-size: 0.75rem; font-weight: 700;">● PORTAL 02: VERIFIED NGO / SHELTER</span>
                                    </div>
                                    <p style="color: #94a3b8; font-size: 0.85rem; margin-top: 4px;">Organization: <strong>Anandham Social Welfare Shelter</strong> &bull; <span style="color: #38bdf8;"><i class="fa-solid fa-landmark"></i> NITI Aayog DARPAN: TN/2026/0123456 (Verified)</span></p>
                                </div>
                            </div>
                            <div style="display: flex; gap: 16px;">
                                <div style="background: rgba(255,255,255,0.04); border: 1px solid rgba(255,255,255,0.08); padding: 8px 16px; border-radius: 12px; text-align: center;">
                                    <div style="font-size: 1.2rem; font-weight: 800; color: #06b6d4;">428</div>
                                    <div style="font-size: 0.7rem; color: #94a3b8; text-transform: uppercase;">Meals Received</div>
                                </div>
                                <div style="background: rgba(255,255,255,0.04); border: 1px solid rgba(255,255,255,0.08); padding: 8px 16px; border-radius: 12px; text-align: center;">
                                    <div style="font-size: 1.2rem; font-weight: 800; color: #10b981;">100% Free</div>
                                    <div style="font-size: 0.7rem; color: #94a3b8; text-transform: uppercase;">Direct NGO Aid</div>
                                </div>
                            </div>
                        </div>

                        <!-- Main Allocation & Handshake Card -->
                        <div style="background: rgba(18,26,47,0.75); border: 2px solid #10b981; border-radius: 22px; padding: 30px; box-shadow: 0 20px 50px rgba(0,0,0,0.6), 0 0 35px rgba(16,185,129,0.18);">
                            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 18px;">
                                <div style="display: flex; align-items: center; gap: 10px;">
                                    <span style="background: rgba(16,185,129,0.2); color: #10b981; border: 1px solid #10b981; padding: 4px 14px; border-radius: 20px; font-weight: 700; font-size: 0.8rem;">✓ MEAL ALLOCATION CONFIRMED</span>
                                    <span style="color: #94a3b8; font-size: 0.85rem;">Order #ORD-2026-8941 &bull; 50 Portions Dum Biryani</span>
                                </div>
                                <span style="color: #38bdf8; font-size: 0.85rem;"><i class="fa-solid fa-location-dot"></i> The Grand Luxury Palace Hotel Kitchen</span>
                            </div>

                            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 24px;">
                                <!-- 4-Digit Handover PIN Box -->
                                <div style="background: #0b1120; border: 2px solid #f59e0b; border-radius: 16px; padding: 24px; text-align: center;">
                                    <p style="color: #f59e0b; font-weight: 700; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 8px;">Your 4-Digit Handover PIN</p>
                                    <div style="font-size: 3.8rem; font-weight: 900; color: #ffffff; letter-spacing: 14px; margin-bottom: 12px; font-family: monospace;">4829</div>
                                    <p style="color: #94a3b8; font-size: 0.8rem; line-height: 1.5;">Show this 4-Digit code to the donor kitchen manager upon arrival to physically verify and complete the food handover.</p>
                                </div>

                                <!-- QR Scanner Box -->
                                <div style="background: #0b1120; border: 1.5px solid rgba(255,255,255,0.12); border-radius: 16px; padding: 20px; display: flex; align-items: center; gap: 20px;">
                                    <div style="width: 130px; height: 130px; background: #fff; border-radius: 12px; padding: 8px; display: flex; align-items: center; justify-content: center; flex-shrink: 0;">
                                        <img src="https://api.qrserver.com/v1/create-qr-code/?size=130x130&data=NOURISH-ORDER-8941-PIN-4829" style="width: 114px; height: 114px;" alt="QR Code">
                                    </div>
                                    <div>
                                        <h4 style="color: #fff; font-size: 1.1rem; margin-bottom: 4px;">In-App QR Code Scanner</h4>
                                        <p style="color: #38bdf8; font-size: 0.8rem; margin-bottom: 8px;">Direct smartphone camera validation</p>
                                        <span style="background: rgba(16,185,129,0.15); color: #10b981; border: 1px solid #10b981; padding: 3px 8px; border-radius: 6px; font-size: 0.72rem; font-weight: 700;">✓ ZERO DISPUTE HANDSHAKE</span>
                                    </div>
                                </div>
                            </div>
                        </div>

                    </div>
                </div>
            `;
        }
    });
    </script>
    """
    s3 = idx_content.replace('id="page-boot-overlay" class="thinking-orb-overlay visible"', 'id="page-boot-overlay" style="display:none;"')
    s3 = s3.replace('</body>', s3_inject + '</body>')
    with open("portal_screen_3_buyer.html", "w", encoding="utf-8") as f:
        f.write(s3)

    # 4. Portal 3: ADMIN PORTAL (Command Center, Verification & Section 135 CSR)
    # Shows System Metrics, Account Verification queue, Handover table, and CSR Audit Report download
    s4_inject = """
    <script>
    window.addEventListener('DOMContentLoaded', () => {
        const overlay = document.getElementById('page-boot-overlay');
        if (overlay) overlay.style.display = 'none';

        const home = document.getElementById('home-portal');
        if (home) home.style.display = 'none';

        const root = document.getElementById('nn-portals-root');
        if (root) {
            root.style.display = 'block';
            root.innerHTML = `
                <div class="portal-wrapper" style="padding-top: 80px; min-height: 100vh; background: #070B14; color: #fff;">
                    <div style="max-width: 1300px; margin: 0 auto; padding: 1.5rem 2rem 5rem;">
                        
                        <!-- Portal Top Header -->
                        <div style="display: flex; justify-content: space-between; align-items: center; background: rgba(18,26,47,0.85); border: 1.5px solid rgba(255,255,255,0.1); border-radius: 20px; padding: 20px 28px; margin-bottom: 24px; backdrop-filter: blur(20px);">
                            <div style="display: flex; align-items: center; gap: 16px;">
                                <div style="width: 48px; height: 48px; border-radius: 14px; background: rgba(245,158,11,0.15); border: 1.5px solid #f59e0b; display: flex; align-items: center; justify-content: center; font-size: 1.4rem; color: #f59e0b;">
                                    <i class="fa-solid fa-gauge-high"></i>
                                </div>
                                <div>
                                    <div style="display: flex; align-items: center; gap: 10px;">
                                        <h2 style="font-size: 1.4rem; font-weight: 800; color: #fff; margin: 0;">ADMIN PORTAL</h2>
                                        <span style="background: rgba(245,158,11,0.2); color: #f59e0b; border: 1px solid #f59e0b; padding: 4px 12px; border-radius: 20px; font-size: 0.75rem; font-weight: 700;">● PORTAL 03: COMMAND CENTER</span>
                                    </div>
                                    <p style="color: #94a3b8; font-size: 0.85rem; margin-top: 4px;">Role: <strong>Central Compliance & ESG Operations</strong> &bull; <span style="color: #10b981;"><i class="fa-solid fa-lock"></i> Full Administrative Authority</span></p>
                                </div>
                            </div>
                            <div style="display: flex; gap: 16px;">
                                <div style="background: rgba(255,255,255,0.04); border: 1px solid rgba(255,255,255,0.08); padding: 8px 16px; border-radius: 12px; text-align: center;">
                                    <div style="font-size: 1.2rem; font-weight: 800; color: #10b981;">12,450</div>
                                    <div style="font-size: 0.7rem; color: #94a3b8; text-transform: uppercase;">Meals Rescued</div>
                                </div>
                                <div style="background: rgba(255,255,255,0.04); border: 1px solid rgba(255,255,255,0.08); padding: 8px 16px; border-radius: 12px; text-align: center;">
                                    <div style="font-size: 1.2rem; font-weight: 800; color: #38bdf8;">18.6 Tons</div>
                                    <div style="font-size: 0.7rem; color: #94a3b8; text-transform: uppercase;">CO2 Offset</div>
                                </div>
                            </div>
                        </div>

                        <!-- Live Handover Ledger Table & CSR Report -->
                        <div style="background: rgba(18,26,47,0.75); border: 1.5px solid rgba(255,255,255,0.1); border-radius: 20px; padding: 24px; backdrop-filter: blur(16px);">
                            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px;">
                                <h3 style="font-size: 1.15rem; font-weight: 700; color: #fff; margin: 0;"><i class="fa-solid fa-file-shield" style="color: #f59e0b;"></i> Real-Time Handover Ledger & Corporate CSR Section 135 Reports</h3>
                                <button style="background: linear-gradient(135deg, #f59e0b, #d97706); border: none; padding: 8px 16px; border-radius: 8px; color: #05101a; font-weight: 700; font-size: 0.82rem; cursor: pointer;">
                                    <i class="fa-solid fa-file-pdf"></i> Generate Section 135 CSR Report
                                </button>
                            </div>

                            <table style="width: 100%; border-collapse: collapse; text-align: left; font-size: 0.85rem;">
                                <thead>
                                    <tr style="border-bottom: 1px solid rgba(255,255,255,0.1); color: #94a3b8;">
                                        <th style="padding: 10px 8px;">ORDER ID</th>
                                        <th style="padding: 10px 8px;">DONOR (FSSAI)</th>
                                        <th style="padding: 10px 8px;">RECIPIENT NGO (DARPAN)</th>
                                        <th style="padding: 10px 8px;">MEALS</th>
                                        <th style="padding: 10px 8px;">HANDSHAKE</th>
                                        <th style="padding: 10px 8px;">CSR CERTIFICATE</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr style="border-bottom: 1px solid rgba(255,255,255,0.06); color: #fff;">
                                        <td style="padding: 12px 8px; font-family: monospace; color: #38bdf8;">#ORD-8941</td>
                                        <td style="padding: 12px 8px;">The Grand Palace (#13326001000001)</td>
                                        <td style="padding: 12px 8px;">Anandham Shelter (TN/2026/0123456)</td>
                                        <td style="padding: 12px 8px; font-weight: 700; color: #f59e0b;">50 Servings</td>
                                        <td style="padding: 12px 8px;"><span style="background: rgba(16,185,129,0.2); color: #10b981; border: 1px solid #10b981; padding: 3px 8px; border-radius: 6px; font-size: 0.72rem; font-weight: 700;">✓ PIN 4829 VERIFIED</span></td>
                                        <td style="padding: 12px 8px;"><span style="background: rgba(245,158,11,0.15); border: 1px solid #f59e0b; color: #f59e0b; padding: 3px 8px; border-radius: 6px; font-size: 0.72rem; font-weight: 700;">✓ AUDIT READY</span></td>
                                    </tr>
                                    <tr style="color: #fff;">
                                        <td style="padding: 12px 8px; font-family: monospace; color: #38bdf8;">#ORD-8940</td>
                                        <td style="padding: 12px 8px;">Crown Plaza Banquet (#13325002000088)</td>
                                        <td style="padding: 12px 8px;">Hope Home (TN/2025/0098712)</td>
                                        <td style="padding: 12px 8px; font-weight: 700; color: #f59e0b;">30 Servings</td>
                                        <td style="padding: 12px 8px;"><span style="background: rgba(16,185,129,0.2); color: #10b981; border: 1px solid #10b981; padding: 3px 8px; border-radius: 6px; font-size: 0.72rem; font-weight: 700;">✓ PIN 3192 VERIFIED</span></td>
                                        <td style="padding: 12px 8px;"><span style="background: rgba(245,158,11,0.15); border: 1px solid #f59e0b; color: #f59e0b; padding: 3px 8px; border-radius: 6px; font-size: 0.72rem; font-weight: 700;">✓ AUDIT READY</span></td>
                                    </tr>
                                </tbody>
                            </table>
                        </div>

                    </div>
                </div>
            `;
        }
    });
    </script>
    """
    s4 = idx_content.replace('id="page-boot-overlay" class="thinking-orb-overlay visible"', 'id="page-boot-overlay" style="display:none;"')
    s4 = s4.replace('</body>', s4_inject + '</body>')
    with open("portal_screen_4_admin.html", "w", encoding="utf-8") as f:
        f.write(s4)

    print("Portal HTML files generated successfully!")

def capture_all_portals():
    screens = [
        ("portal_screen_1_home.html", "assets/portal_shot_1_home.png"),
        ("portal_screen_2_seller.html", "assets/portal_shot_2_seller.png"),
        ("portal_screen_3_buyer.html", "assets/portal_shot_3_buyer.png"),
        ("portal_screen_4_admin.html", "assets/portal_shot_4_admin.png"),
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
        print(f"Captured: {p} ({os.path.getsize(abs_p):,} bytes)")

if __name__ == "__main__":
    generate_and_capture_portals()
    capture_all_portals()

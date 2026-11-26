<p align="center">
  <img src="assets/nourish_network_logo.png" alt="Nourish Network Logo" width="140" style="border-radius: 50%;" />
</p>

<h1 align="center">Nourish Network</h1>

<p align="center">
  <strong>A Real-Time Digital Surplus Food Allocation & Regulatory Verification Ecosystem</strong><br>
  Bridging commercial food donors with verified non-profits to eliminate edible food waste and combat urban hunger.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Node.js-18.x%20%7C%2020.x-339933?style=flat-square&logo=node.js&logoColor=white" alt="Node.js" />
  <img src="https://img.shields.io/badge/Express-5.x-000000?style=flat-square&logo=express&logoColor=white" alt="Express" />
  <img src="https://img.shields.io/badge/Database-PostgreSQL%20%2B%20SQLite3-4169E1?style=flat-square&logo=postgresql&logoColor=white" alt="Database" />
  <img src="https://img.shields.io/badge/Real--Time-Socket.io-010101?style=flat-square&logo=socket.io&logoColor=white" alt="Socket.io" />
  <img src="https://img.shields.io/badge/Security-bcrypt%20%2B%20JWT-F7DF1E?style=flat-square&logo=jsonwebtokens&logoColor=black" alt="Security" />
  <img src="https://img.shields.io/badge/UN%20SDG-Goal%202%20%26%2012-E5243B?style=flat-square" alt="UN SDGs" />
  <img src="https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square" alt="License" />
</p>

---

## 📌 Executive Summary

Every year, millions of tonnes of freshly prepared, nutritious food are discarded by commercial kitchens—restaurants, banquet halls, hotels, and caterers—while millions of individuals experience severe food insecurity. 

**Nourish Network** resolves this distribution failure through a real-time, regulatory-compliant web platform. By coupling instant event notifications with statutory safety credentials (**FSSAI 14-digit validation** for vendors and **NITI Aayog NGO DARPAN ID** verification for shelters), Nourish Network provides a tamper-proof pipeline from commercial surplus kitchen to community plate.

---

## 📑 Table of Contents

- [Core Value Proposition](#-core-value-proposition)
- [Three-Portal Ecosystem](#-three-portal-ecosystem)
- [Key Technical Innovations](#-key-technical-innovations)
- [System Architecture](#-system-architecture)
- [Technology Stack](#-technology-stack)
- [Repository Structure](#-repository-structure)
- [Local Development & Setup](#-local-development--setup)
- [Environment Configuration](#-environment-configuration)
- [FSSAI & DARPAN Verification Guide](#-fssai--darpan-verification-guide)
- [API Reference](#-api-reference)
- [Cloud Deployment (Render + Supabase)](#-cloud-deployment-render--supabase)
- [Project Contributors & Academic Credits](#-project-contributors--academic-credits)
- [License & Contributions](#-license--contributions)

---

## 🎯 Core Value Proposition

- **Zero-Latency Surplus Broadcasts**: Meals are listed in under 60 seconds and instantly dispatched to verified community recipients via WebSockets and automated emails.
- **Statutory Safety & Anti-Fraud**: Pre-registration algorithms validate 14-digit FSSAI licenses and NGO DARPAN numbers before permissions to post or claim meals are granted.
- **Secure Meal Handover (PIN & QR)**: Every claim generates an encrypted 6-digit pickup PIN and dynamic QR code scanned upon physical collection.
- **CSR & ESG Metric Tracking**: Automated carbon offset calculations, kilograms diverted, and meal counts satisfy Section 135 Companies Act corporate sustainability audits.

---

## 🏛️ Three-Portal Ecosystem

Nourish Network delivers purpose-built dashboards designed for each stakeholder:

```
┌────────────────────────────────────────────────────────────────────────┐
│                        NOURISH NETWORK ECOSYSTEM                       │
└───────────────────────────────────┬────────────────────────────────────┘
                                    │
         ┌──────────────────────────┼──────────────────────────┐
         ▼                          ▼                          ▼
┌──────────────────┐       ┌──────────────────┐       ┌──────────────────┐
│  DONOR / VENDOR  │       │  BENEFICIARY NGO │       │  ADMIN / AUDIT   │
│      PORTAL      │       │      PORTAL      │       │  COMMAND CENTER  │
├──────────────────┤       ├──────────────────┤       ├──────────────────┤
│• 14-digit FSSAI  │       │• DARPAN ID check │       │• Audit analytics │
│  license parsing │       │• Real-time feed  │       │• User management │
│• Meal publishing │       │• Instant claiming│       │• Role elevation  │
│• Photo uploads   │       │• 6-digit PIN/QR  │       │• Carbon savings  │
│• Handover verify │       │  pickup pass     │       │  CSR data export │
└──────────────────┘       └──────────────────┘       └──────────────────┘
```

1. **Food Donor / Vendor Portal**
   - For restaurants, caterers, supermarkets, and banquet halls.
   - List prepared dishes with portion counts, dietary attributes, safe consumption windows, and photos.
   - Verify handovers on-site by entering the recipient's 6-digit PIN or scanning their dynamic QR code.

2. **Recipient / NGO Portal**
   - For registered non-profits, orphanages, old-age homes, and community feeding programs.
   - Live stream of available surplus food with distance indicators and expiry counters.
   - Rapid reservation system that prevents multi-party claiming races.

3. **Central Admin & CSR Command Center**
   - Oversight dashboard reviewing active listings, real-time claims, and verification statuses.
   - Exportable analytics showing total meals redistributed, metric tonnes diverted, and estimated CO2 emission reductions.

---

## ⚡ Key Technical Innovations

### 1. Statutory Credential Parsing Engines
* **FSSAI Food Safety Verification**:
  Decodes any standard 14-digit FSSAI registration number:
  $$\text{FSSAI Format: } [T][SS][YY][OOO][SSSSSS]$$
  - `T` (1 digit): License Classification (1 = Licensed Business, 2 = Registered Operator).
  - `SS` (2 digits): State Code (e.g., 33 = Tamil Nadu, 29 = Karnataka, 27 = Maharashtra).
  - `YY` (2 digits): Registration year.
  - `OOO` (3 digits): District/Authority identifier.
  - `SSSSSS` (6 digits): Unique establishment serial number.
* **NITI Aayog DARPAN Validation**:
  Guarantees non-profit authenticity by enforcing standard state registration syntax (e.g., `TN/2026/0123456`) before granting access to claim food.

### 2. Dual-Engine Notification Dispatcher
Cloud platforms (such as Render free tiers) block outbound SMTP connections on standard ports 465 and 587. Nourish Network incorporates an intelligent fallback mechanism:
* **Primary (Cloud Deployments)**: Google Apps Script Webhook HTTPS Bridge transmitting notifications over TLS Port 443.
* **Secondary (Local Development)**: Pre-warmed Nodemailer connection pool communicating directly with Gmail SMTP.

### 3. Hybrid Database Strategy
* **Cloud Mode (PostgreSQL via Supabase)**: Scalable, persistent relational storage with SSL pooling suited for multi-instance deployments.
* **Offline/Local Mode (SQLite3 WAL)**: Auto-initialized zero-config storage in Write-Ahead Logging mode (`database.sqlite`), allowing local development and offline demonstrations without cloud credentials.

### 4. Dynamic Handover Authentication
To prevent theft, unauthorized interception, or resale of donated meals:
- When an NGO claims a batch, the system issues a time-bound **6-digit cryptographic PIN** alongside a dynamic QR code.
- At the time of pickup, the vendor confirms receipt by entering the PIN or scanning the QR code with the built-in browser scanner (`html5-qrcode`).

---

## 🏗️ System Architecture

```mermaid
sequenceDiagram
    autonumber
    actor Vendor as Food Donor (Vendor)
    participant Server as Express REST & Socket.io
    participant DB as Supabase PostgreSQL / SQLite
    participant Mailer as Dual-Engine Email Dispatcher
    actor NGO as Beneficiary (NGO)

    Vendor->>Server: Register account with 14-digit FSSAI code
    Server->>Server: Parse & validate license parameters
    Server->>DB: Store verified vendor credentials
    
    Vendor->>Server: Publish surplus meal batch + pickup window
    Server->>DB: Persist listing in database
    Server->>Mailer: Trigger background email alert
    Server-->>NGO: Broadcast listing via WebSocket room
    
    NGO->>Server: Claim meal listing
    Server->>DB: Mark listing claimed & generate 6-digit PIN / QR pass
    Server-->>Vendor: Update dashboard status (Reserved)
    
    NGO->>Vendor: Present physical pickup pass (PIN / QR)
    Vendor->>Server: Submit handover verification
    Server->>DB: Update order status to Completed
    Server-->>Vendor: Handover confirmed, record CSR metrics
    Server-->>NGO: Issue distribution receipt
```

---

## 🛠️ Technology Stack

| Layer | Technologies |
|---|---|
| **Frontend** | HTML5, Modern Vanilla JavaScript (ES6+), Vanilla CSS Glassmorphism, Font Awesome, Canvas Confetti |
| **Backend** | Node.js (>=18.0), Express.js 5.x, Multer (multipart upload handling) |
| **Real-Time** | Socket.IO (bidirectional room-based event synchronization) |
| **Databases** | PostgreSQL (Supabase Cloud with pg driver) + SQLite3 (Local WAL Engine) |
| **Authentication** | JSON Web Tokens (JWT), bcryptjs (10 salt rounds = 1,024 hash cycles) |
| **Verification & QR** | HTML5-QRCode Scanner, Crypto-generated time-bound PINs, FSSAI Regex Parser |
| **Email Services** | Google Apps Script HTTPS Bridge (Primary) + Nodemailer SMTP (Fallback) |
| **Hosting & Cloud** | Render.com Web Services, Supabase Managed Database |

---

## 📂 Repository Structure

```
NOURISH-NETWORK/
├── .github/
│   ├── workflows/
│   │   └── ci.yml                     # Continuous integration build & lint workflow
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md              # Standard bug report template
│   │   └── feature_request.md         # Enhancement proposal template
│   └── pull_request_template.md       # Pull request checklist & guidance
├── assets/                            # Brand assets, logos, and UI screenshot captures
│   ├── nourish_network_logo.png
│   ├── real_index_screenshot.png
│   └── ...
├── auth/
│   ├── firebase-init.js               # Firebase authentication bridge
│   └── handler.js                     # Authentication logic & role dispatching
├── middleware/
│   └── auth.js                        # JWT validation & role-based gatekeepers
├── .env.example                       # Sanitized template of required environment keys
├── .gitignore                         # Git exclusion rules
├── database.js                        # Hybrid DB connector (Supabase PostgreSQL + SQLite3)
├── index.html                         # Public landing page & registration entry point
├── dashboard.html                     # Unified role-driven operational dashboard
├── mailer.js                          # Dual-engine notification dispatcher
├── package.json                       # Project dependencies and script declarations
├── reset-db.js                        # Database clean & reseed script
├── script.js                          # Client-side state, Socket.io clients & UI handlers
├── server.js                          # Core Express backend server & socket initialization
├── styles.css                         # Custom responsive styles and animations
├── CONTRIBUTING.md                    # Contributor guidance and pull request rules
├── CODE_OF_CONDUCT.md                 # Community collaboration expectations
├── SECURITY.md                        # Security policy and disclosure process
└── LICENSE                            # MIT License
```

---

## 🚀 Local Development & Setup

### Prerequisites
- [Node.js](https://nodejs.org/) version 18.0.0 or higher
- [Git](https://git-scm.com/) installed on your operating system

### 1. Clone the Repository
```bash
git clone https://github.com/Tharunchokkanathan/Nourish__Network.git
cd Nourish__Network
```

### 2. Install Project Dependencies
```bash
npm install
```

### 3. Configure Environment Variables
Create a local `.env` configuration file:
```bash
cp .env.example .env
```
*(When running locally without a cloud database, simply leave `DATABASE_URL` empty; the server will automatically launch with local SQLite3.)*

### 4. Initialize Database
To seed sample demo listings and default schemas:
```bash
npm run reset-db
```

### 5. Launch the Application
For regular execution:
```bash
npm start
```
For hot-reloading development server:
```bash
npm run dev
```

The application will be accessible at:
```
http://localhost:3000
```

---

## 🔑 Environment Configuration

Key configuration variables defined in `.env`:

| Key | Description | Default / Example |
|---|---|---|
| `PORT` | Local network port for the Express application | `3000` |
| `NODE_ENV` | Environment mode (`development` or `production`) | `development` |
| `DATABASE_URL` | PostgreSQL connection string (Supabase). Leave unset for SQLite. | `postgresql://postgres:pwd@...` |
| `JWT_SECRET` | Secret key used to sign session tokens | Long randomized string |
| `GMAIL_HTTP_BRIDGE`| Google Apps Script Webhook URL for cloud email dispatch | Google Script Web App URL |
| `GMAIL_USER` | Email address used for local Nodemailer testing | `your-email@gmail.com` |
| `GMAIL_APP_PASS` | 16-character Google App Password for SMTP | `abcd efgh ijkl mnop` |

---

## 🧪 FSSAI & DARPAN Verification Guide

To test donor and recipient onboarding, you may use these pre-formatted sample identifiers:

### Sample Valid FSSAI Licenses (Vendors)
| Jurisdiction | Classification | Year | Sample License Code |
|---|---|---|---|
| Chennai, Tamil Nadu | Commercial License | 2026 | `13326001000001` |
| Coimbatore, Tamil Nadu | Registered Operator | 2026 | `23326002000042` |
| Bengaluru, Karnataka | Commercial License | 2025 | `12925001000099` |
| Mumbai, Maharashtra | Commercial License | 2026 | `12726001000088` |

### Sample Valid DARPAN IDs (NGOs)
- `TN/2026/0123456` (Tamil Nadu)
- `KA/2025/0098765` (Karnataka)
- `MH/2026/0045123` (Maharashtra)

### Fast-Track Demonstration Tokens
For rapid local evaluation, test tokens are pre-configured:
- Donor Demo Token: `demo-token-seller` (Elite Catering Services)
- Recipient Demo Token: `demo-token-buyer` (Global Outreach NGO)

---

## 📡 API Reference

### Authentication & Account
- `POST /api/register` — Create a new Vendor or NGO account with license validation.
- `POST /api/login` — Authenticate and receive a JWT session token.
- `GET /api/user/me` — Retrieve the currently authenticated user's profile.
- `PUT /api/user/me` — Update organizational contact details and operating hours.

### Surplus Listings
- `GET /api/listings` — Fetch active available meal listings with optional filtering.
- `POST /api/listings` — Publish a new surplus food batch (Vendor authenticated).
- `PUT /api/listings/:id` — Modify an existing active listing.
- `DELETE /api/listings/:id` — Cancel an unreserved listing.
- `POST /api/upload` — Upload meal photographs (Multer processed).

### Claims & Distribution
- `POST /api/listings/claim` — Reserve surplus portions (NGO authenticated).
- `POST /api/checkout` — Finalize claim and issue digital pickup pass.
- `GET /api/orders` — List claims associated with the authenticated account.
- `POST /api/orders/:id/verify-handover` — Submit 6-digit PIN or scanned QR code to confirm transfer.

### Administration & Metrics
- `GET /api/admin/stats` — Platform aggregates: meals rescued, carbon offset, active participants.
- `GET /api/admin/users` — List and audit registered user accounts.
- `PATCH /api/admin/users/:id/verify` — Approve or reject pending accounts.

---

## ☁️ Cloud Deployment (Render + Supabase)

Nourish Network is architected for zero-cost cloud deployment:

1. **Database Setup (Supabase)**:
   - Create a free PostgreSQL instance on [Supabase](https://supabase.com).
   - Copy the Transaction Pooler connection string (`postgresql://postgres...:6543/postgres`).
2. **Web Service Setup (Render)**:
   - Create a new Web Service on [Render](https://render.com) linked to your GitHub repository.
   - Build Command: `npm install`
   - Start Command: `npm start`
   - Add environment variables: `DATABASE_URL`, `JWT_SECRET`, `GMAIL_HTTP_BRIDGE`.
3. Deployments automatically migrate tables on initial connection boot.

---

## 👥 Project Contributors & Academic Credits

Developed as part of **Designathon 2.0 / Mini Project / SIH Initiative** at:

**Rajalakshmi Institute of Technology (RIT), Chennai**  
*An Autonomous Institution | Affiliated to Anna University*  
*Department of Computer Science and Engineering*

### Project Authors
- **Tharun C** — B.E. Computer Science & Engineering (Register No: `2117250030096`)
- **Vakati Pavan Kumar** — B.E. Computer Science & Engineering (Register No: `2117250030100`)

---

## 📜 License & Contributions

- Distributed under the open-source **[MIT License](LICENSE)**.
- Contributions, issue reports, and feedback are welcomed! Please review our **[Contributing Guidelines](CONTRIBUTING.md)** and **[Code of Conduct](CODE_OF_CONDUCT.md)** before submitting pull requests.

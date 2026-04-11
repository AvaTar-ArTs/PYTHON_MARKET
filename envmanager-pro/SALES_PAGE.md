# 🔑 EnvManager Pro

**Professional API Key Management System • 130+ Keys • 18 Categories • Auto-Loading • Security Auditing**

---

## 📦 What You Get

A complete API key management framework for developers who work with multiple services. **Organize, secure, and access all your API keys from a single, beautiful dashboard.**

No more scattered `.env` files. No more forgotten keys. No more security gaps.

---

## 🎯 Who This Is For

- **Full-Stack Developers** juggling 10+ API keys across services
- **DevOps Engineers** managing team API credentials
- **AI Developers** with keys for OpenAI, Anthropic, Groq, etc.
- **Freelancers & Agencies** managing client API keys
- **Teams** who need standardized key management

---

## ✨ Key Features

### 📊 Interactive Dashboard
Beautiful terminal UI showing all 18 categories, 130+ keys at a glance. Color-coded status, progress bars, and instant search.

### ⚡ Auto-Loading System
One command loads all keys into your environment. No more `source .env` for 18 files.

```bash
eval $(envmanager load)
# All 130+ keys now in environment
```

### 🔒 Security Auditing
- Key length validation
- Weak key detection
- Expiration tracking
- Usage monitoring
- Backup management

### 📁 Intelligent Organization
Keys organized by domain:
- 🤖 LLM APIs (OpenAI, Anthropic, Groq)
- 🐙 GitHub (tokens, OAuth)
- ☁️ Google Cloud (GCP, Vertex AI)
- 📊 SEO & Analytics (Ahrefs, SEMrush)
- 🎵 Audio & Music (Suno, ElevenLabs)
- And 13 more categories...

### 🔄 Key Rotation
Built-in rotation workflow:
1. Generate new key
2. Validate it works
3. Update .env file
4. Backup old key
5. Log the change

### 💾 Backup & Recovery
- Automatic backups on every change
- Versioned backup history
- One-click restore
- Cross-machine sync support

---

## 🚀 Quick Start

```bash
# 1. Install
pip install envmanager-pro

# 2. Initialize
envmanager init

# 3. Launch dashboard
envmanager dashboard

# 4. Load all keys
eval $(envmanager load)
```

---

## 📁 Directory Structure

```
envmanager-pro/
├── README.md                    # This file
├── SALES_PAGE.md                # Product sales copy
├── dashboard/
│   └── envmanager.py            # Interactive TUI dashboard
├── configs/
│   ├── categories.json          # Category definitions
│   ├── templates.env            # Key templates
│   └── validation-rules.json    # Key validation
├── scripts/
│   ├── setup.sh                 # Installation script
│   ├── loader.sh                # Auto-loading script
│   ├── rotate.sh                # Key rotation
│   ├── backup.sh                # Backup management
│   └── security-audit.sh        # Security checks
├── templates/
│   ├── .env.example             # Template env file
│   └── loader.sh.template       # Loader template
└── docs/
    ├── INSTALLATION.md          # Setup guide
    ├── SECURITY.md              # Security best practices
    └── MIGRATION.md             # Migrate from existing setup
```

---

## 💰 Pricing

### EnvManager Pro
**$59** (one-time purchase, lifetime access)

### Includes
- Interactive dashboard
- Auto-loading system
- Security auditing
- Backup management
- Key rotation tools
- Complete documentation
- Free updates

---

## 🔒 30-Day Money-Back Guarantee

If this doesn't save you time managing API keys, get a full refund.

---

**Click "I want this" to get EnvManager Pro.**

Stop losing API keys. Start managing them like a pro.

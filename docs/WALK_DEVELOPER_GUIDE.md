# iyou_walk — Developer Guide & Canonical Architecture

**Version:** 0.1.0 · Django 5.2 / Python 3.13+ · License: AGPL-3.0  
**Slug:** `walk` · **Accent Color:** Forest Green (`green-600` / `#16A34A`)  
**Domain:** `walk.iyou.me` (Local: `http://127.0.0.1:8015`)

---

## 1. System Overview & Mission
`iyou_walk` is a sovereign, hyper-local coordination mesh for pedestrians and dog owners. It facilitates:
1. **Paws & Pack:** Matching dog temperaments, exercise paces, and group pack walks.
2. **Safe Stride:** Web-of-Trust (WoT) gated walking companions for early morning, night, or transit connections.
3. **Social & Habit Loops:** Spontaneous walking beacons, stroller loops, and trail meetups.

The platform holds zero user PII, takes zero transactional cuts, and isolates data horizontally by geographic subdomains.

---

## 2. Technology Stack & Identity Model
* **Runtime:** Python 3.13+ managed via `uv`
* **Framework:** Django 5.2 (DRF-free endpoint design)
* **Auth Backend:** Secretless PKCE OpenID Connect via `iyou_idp` (`apps/core/auth.py`)
* **Session Engine:** Signed cookies (`walk_sessionid`, `walk_csrftoken`)
* **Geographic Middleware:** `apps/core/middleware.py` (Right-to-Left FIPS/ISO slicing)
* **Static Distribution:** WhiteNoise with compressed manifest storage

---

## 3. UI Layer Standards
* **Layer 0 (`_ecosystem_bar.html`):** Floating top navigation linking all satellites.
* **Layer 1 (`_standard_header.html`):** App identity with Forest Green branding, pulse status, and Sovereign Key ingress.
* **Layer 2 (`_nav.html`):** Localized Pace switchers (`All`, `Dogs / Pack`, `Safety Buddy`, `Trail Loops`).

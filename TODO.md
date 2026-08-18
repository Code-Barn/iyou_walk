# TODO — iyou_walk Roadmap

## Phase 1: Core Infrastructure
- [x] Repository bootstrap & 3-layer template layout
- [x] OIDC PKCE passwordless identity mapping
- [x] Geographic subdomain routing middleware

## Phase 2: Interactive Features
- [x] WalkBeacon data model & interactive filter HUD
- [x] Beacon creation form & POST endpoint
- [x] Geographic scope indicator in nav
- [x] Enhanced beacon cards with DID display & join actions

## Phase 3: Trust & Communication
- [ ] Web-of-Trust (WoT) trust-distance scoring bridge with iyou_safe
- [ ] Ephemeral XMPP/OMEMO temporary room provisioning via prosody

## Phase 4: Rich Media & Relay
- [ ] Blossom (BUD-01) GPX/GeoJSON trail upload attachment support
- [ ] Nostr kind:30023 / kind:20262 walk beacon relay gossiping

## Phase 5: Production Deployment
- [ ] Production Dockerfile & Helm deployment in k3s_vm
- [x] Helm chart scaffolded (`apps/iyou-walk/`) with deployment, service, ingress, wildcard IngressRoute, ExternalSecret
- [x] Deploy script created (`scripts/deploy-walk-remote.sh`) with 6-stage pipeline

### 🗄️ Database & Storage Persistence (Phase 3 Prep)
- [ ] **SQLite hostPath Persistence / PostgreSQL Migration:** The current Helm chart runs with local SQLite. For long-term persistence across pod restarts on K3s, either mount a hostPath volume at `/var/lib/k3s-data/iyou-walk/` for `db.sqlite3` or add a PostgreSQL sidecar container (matching `apps/iyou-name/` or `apps/iyou-poly/`).
- [ ] **Seed Demo Strides:** Add an idempotent management command (`seed_demo_beacons.py`) to populate initial local and pack walk examples for new visitors.

### 🛡️ Cross-Ecosystem Interop (Phase 3 & 4 Roadmap)
- [ ] **`iyou_safe` Web-of-Trust (WoT) Bridge:** Hook `_compute_trust_score(responder_did, host_did)` into `Safe Stride` beacons to enforce a maximum graph trust distance (≤ 2) for night walks.
- [ ] **Transient XMPP/OMEMO Coordination Rooms:** Auto-generate temporary session JIDs (`walk_{uuid[:12]}@iyou.me`) for encrypted coordinate chat when two users agree to stride together.
- [ ] **Blossom (BUD-01) Media & Route Profiles:** Add image upload attachments for dog profiles and GPX/GeoJSON loop attachments hashed to Blossom.
- [ ] **Nostr Relay Gossiping:** Broadcast active beacons as ephemeral NIP-01/Kind 30023 events across distributed relays.

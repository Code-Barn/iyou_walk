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

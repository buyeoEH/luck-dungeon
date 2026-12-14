# LUCK Dungeon 2.5D recovery.1 — isolated runnable preview
Original Sites (reference only, unchanged): https://luck-dungeon-25d-playtest.csmh-1.chatgpt.site
Source baseline: archived standalone LUCK-v0.3.19-main-media.html (27,300,361 bytes), NOT original 2.5D Sites source.
Preview: 0.4.0-recovery.1 / 25d-recovery-040-1. Runnable HTML saved in Library /LUCK/2.5D-recovery.1/. This is not a production release or deployed site.
Build from the exact standalone baseline:
```sh
python integration/25d-v040/recovery/build.py /path/to/LUCK-v0.3.19-main-media.html LUCK-2.5D-v0.4.0-recovery.1.html
```
The adapter reuses the original rules and media, adds a perspective-style field, role borders, shop previews, promotion display sorting, deck/catalog controls, result summary and detail graphs, and motion settings. The one deliberate engine change is the agreed card pierce +1/+2 correction. Cloud configuration is disabled for this recovery preview to prevent mixing unverified runs into production. Existing Sites and DB are untouched.
Verification: 19 JS scripts syntax checked; actual extracted resolvePierce317 produced the requested three damage arrays; 390px Chromium DOM fixture with in-memory localStorage reached initial hand 5/AP 2, deck filters, shop navigation, R1 combat calculation and forced result UI with 7 charts, no page errors. Direct navigation was blocked in the test environment. Full run, actual mobile, real persistent storage, card selection edge cases, all special animations, online log receipt and production release remain unverified. See TEST.txt.
The original 2.5D screen and motion renderer have not been recovered. No claim of visual parity. Do not promote to main or publish as 0.4.0 final. Existing staging CI checks module tests only.

# Next Agent Session Starter

Paste the block below as the first message of the new Agent conversation. It carries no authority of its own: the live repository state, the active Parent package and the owner instruction remain the only authorization.

## Paste-ready starter

```
Lanjut sebagai Tenzo Unified Engineering Brain Agent. Sesi sebelumnya ditutup di PROMPT 42
(session 3). Baca dulu, jangan langsung menulis:

1. TenzoNkz/Brain-Memory main, tree rekursif lengkap (truncated=false): AGENTS.md,
   brain/operations/AI_AGENT_SESSION_STATE.md, brain/operations/00_WORK_STATUS.md,
   brain/operations/AGENT_SKILL_CATALOG.md, brain/registries/decisions/DECISION_LOG.md
   (DEC-BRAIN-039), brain/operations/PARENT_EXECUTION_PACKAGE.md.
2. Verifikasi skill: panggil invoke_skill("flutter-testing"). Kalau PASS, katalog sudah
   memuat 14 skill user-scope; kalau Unknown skill, jalankan
   python3 scripts/restore_agent_skills.py lalu laporkan bahwa satu percakapan baru lagi
   diperlukan sebelum katalog terbentuk.
3. TenzoNkz/JE-Cooler-X-NewRepo main: konfirmasi head terakhir cac623b7 (tree 56bb7f38),
   baca docs/records/UI_VOLTAGE_INDICATOR_2026-12-22.md, docs/design/DESIGN_NOTES.md,
   app/lib/jex_animated_icon.dart, app/lib/dashboard_control_tabs.dart dan 4 golden PNG.

Lalu kerjakan satu batch UI (presentation only) berurutan, satu commit series:
A. Rampa termal: 35°C menghasilkan khaki #E0D379 karena interpolasi RGB cyan→amber;
   perbaiki ke jalur hue/perceptual, cek ulang 31–39°C untuk Battery dan Hotside.
B. Audit 30 dp dua tema untuk Speed, Fan, Adaptive, Peltier dengan kriteria terukur.
C. Tipografi baris Home + string terpanjang ID/EN pada lebar 320 dp.
D. Touch target submenu/header minimal 48 dp.
E. Kontras outline tile di light mode.
F. Test penjaga permanen: render 7 glyph x 2 tema pada 30 dp, assert rasio kontras dan
   bounds/centering supaya kelas bug "5V == tidak terhubung" tidak kembali.

Gates: flutter analyze --no-fatal-infos 0 error/warning, flutter test penuh, regenerate
golden, lalu Android Source Validation dan non-publishing Debug APK pada SHA yang sama.
Release v1.4.1 hanya kalau saya minta. Jangan klaim apa pun yang belum terbukti.
```

## What the starter deliberately does not do

- It does not create, extend or revive a Parent package. A READY package or an owner work order is still required before any write.
- It does not authorize a Release, a store publication, Firmware, hardware, OTA, BLE/P1 or device operations.
- It does not reset or inherit the ChatGPT counters; each ChatGPT conversation keeps its own ten-message lifecycle.

## State the new session must inherit

| Field | Value at session close |
|---|---|
| Agent session closed | 3 |
| Prompt counter at close | 42 |
| Next session | 4, its own monotonic counter starting at 1 |
| Successor product head | `cac623b789a35f589d453696cd429a6b0decad19e9842758646acd6a13a297ef` (tree `56bb7f38…`) |
| Last published build | `v1.4.0` on `81ccf300…`, release run `51121725378` |
| Skill scopes | user `~/.agents/skills` (29 directories: 14 third-party plus 15 product mirrors), project `.agents/skills` in each repository |
| Open owner decisions | single-batch UI go-ahead; whether to cut `v1.4.1`; disposition of the legacy `jexfyz-latest` `1.4.0+7` assets |

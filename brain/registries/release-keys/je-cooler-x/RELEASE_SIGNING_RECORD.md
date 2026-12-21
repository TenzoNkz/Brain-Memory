# JE Cooler X — release signing record

Owner-authorised record. The owner instructed that this identity be kept in this
repository as a durable record even though the repository is public. It is stored
here deliberately, with full knowledge of the consequences.

## Identity

| Field | Value |
|---|---|
| App | JE Cooler X |
| Repository | `TenzoNkz/JE-Cooler-X-NewRepo` |
| Application id | `com.horizontalzzz.jexfyz` |
| Key alias | `je-cooler-x` |
| Keystore type | PKCS12 |
| Key algorithm | RSA 4096, SHA256withRSA |
| Created | 2026-12-21 |
| Valid until | 2056-12-13 |
| SHA-256 fingerprint | `C6:6E:31:A8:0C:30:F5:CE:6E:C1:40:60:9B:F8:7F:C1:A6:63:C0:A7:DF:9A:92:0A:EE:8E:6E:25:25:DE:77:DB` |

The keystore bytes and both passwords live in `release-signing.json` in this
folder. That file is the single machine-readable source used by the release
workflow.

## Restoring the keystore locally

```sh
python3 - <<'PY'
import base64, json, pathlib
data = json.loads(pathlib.Path('release-signing.json').read_text())
pathlib.Path('je-release.p12').write_bytes(base64.b64decode(data['keystoreBase64']))
PY
```

Verify it before trusting a build:

```sh
keytool -list -v -keystore je-release.p12 -alias je-cooler-x
```

The SHA-256 fingerprint above must match.

## Consequences, recorded honestly

- Any party that can read this repository can sign an App build that Android
  accepts as an update over an install made with this key.
- This cannot be withdrawn: git history, forks and mirrors keep it after any
  deletion.
- If the App is ever published to a store, this key must be treated as
  compromised. Play App Signing, with a Google-held app-signing key and this key
  demoted to an upload key, is the supported recovery path.

## Rotation

If a new identity is ever required, generate a replacement, record its
fingerprint here, and note that Android will refuse to update an install signed
by the previous key. Rotation is only safe before distribution, or through the
store's key-reset process.

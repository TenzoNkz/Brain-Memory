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
| Key alias | `je-cooler-x` (retired 2026-12-22) |
| Keystore type | PKCS12 |
| Key algorithm | RSA 4096, SHA256withRSA |
| Created | 2026-12-21 |
| Valid until | 2056-12-13 |
| SHA-256 fingerprint | `C6:6E:31:A8:0C:30:F5:CE:6E:C1:40:60:9B:F8:7F:C1:A6:63:C0:A7:DF:9A:92:0A:EE:8E:6E:25:25:DE:77:DB` |
| Status | **RETIRED — treat as compromised** |

## Status: retired, not to be used again

The keystore bytes and both passwords for this identity were committed to this
public repository. They were purged from the working tree and from every commit
on 2026-12-22, but a public exposure is not reversible by deletion: the values
were readable, and git history copies may survive in caches, clones and mirrors.

Consequences, recorded honestly:

- Anyone who read the material can sign a build that Android accepts as an
  update over an install made with this key.
- `v1.0.0` and `v1.1.0` were signed with it and are therefore not a trustworthy
  identity for distribution.
- No buyer holds an install yet, so rotation costs no upgrade continuity.

Replacement: `je-cooler-x-2026`, held only in the repository's Actions secrets.

| Field | Value |
|---|---|
| Key alias | `je-cooler-x-2026` |
| Keystore type | PKCS12, RSA 4096, SHA256withRSA |
| Subject | `CN=JE Cooler X, OU=Release, O=TenzoNkz, C=ID` |
| Valid | 2026-12-22 to 2056-12-14 |
| SHA-256 fingerprint | `30:E8:65:19:E2:29:D7:80:D5:35:E6:8D:AE:83:72:3B:D1:AC:A8:D2:52:07:F9:4A:9F:5D:9C:28:9E:7F:4A:0A` |
| Secret names | `ANDROID_KEYSTORE_BASE64`, `ANDROID_STORE_PASSWORD`, `ANDROID_KEY_ALIAS`, `ANDROID_KEY_PASSWORD` |

Proven on 2026-12-22 by release run `50997590436` on `efb2d2b` and by an
independent read of the published universal APK, which reports this fingerprint
and versionName `1.1.1` / versionCode `3`.

## Restoring an identity locally

Never from this repository. Restore from the Actions secret instead:

```sh
gh secret list --repo TenzoNkz/JE-Cooler-X-NewRepo
```

and decode the base64 secret into a temporary file inside the build job only.

## Rotation

Generate a replacement, keep the private material in Actions secrets, record
only the fingerprint here, and note that Android refuses to update an install
signed by a previous key. Rotation is safe before distribution and otherwise
requires the store's key-reset process, which this project does not use.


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

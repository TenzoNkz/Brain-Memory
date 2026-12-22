# Release keys

Records of App release signing identities.

Each subfolder holds one identity's public record: `RELEASE_SIGNING_RECORD.md`.
These repositories are public, so a record here is world-readable.

## Rule adopted after the 2026-12-22 exposure (DEC-BRAIN-034)

Keystore bytes and passwords are never stored in this repository. They live only
in GitHub Actions repository secrets for the repository that builds the App.
A record here may state the alias, algorithm, validity window, applicationId and
SHA-256 fingerprint, because those are public facts that a user can verify
against a downloaded artefact.

A private key committed to a public repository is a compromise, not a backup:
anyone can sign an update that a device will accept. If a key material file is
ever committed by mistake, purge it from history and rotate the identity before
the first distribution.

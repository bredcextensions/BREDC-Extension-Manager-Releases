# Working on BREDC Extension Manager distribution

Develop on `testing` in `bredcextensions/BREDC-Extension-Manager-Releases`. Read [the adoption record](BREDC-GUIDELINES.md) and the BREDC Joomla extension development guidelines 1.0.0 Stable and shared AGENTS.md, revision `6c262f16e9ad0c878c292ebf0c7e507cf3fe251c`. Authorised maintainers can obtain the handbook from the internal knowledge base. Ask an authorised maintainer for the internal BREDC Extension Manager distribution handoff and decision log in the BREDC knowledge base. Review the current branch, open holds and unrelated edits first. Check Joomla-Brain examples against supported CMS versions.

## Product boundaries

Joomla 6 test sites. This repository distributes 1.18.0-rc20 and its update XML.

Treat published archives as immutable. Verify the four manifests, version, URL and digest against the selected channel. Keep experimental changes separate from public delivery.

## Local checks from the repository root

Run `(cd dist && sha256sum -c pkg_bredcextensions-1.18.0-rc20.zip.sha256)` and `unzip -t dist/pkg_bredcextensions-1.18.0-rc20.zip`. To reproduce locally, follow the README extraction layout in a new directory, create dist and run `python3 build.py` beside the package manifest.

Preserve existing identifiers, settings, user data and supported upgrades. Check Joomla permissions, CSRF protection, output escaping, translations and keyboard access where affected. Use synthetic fixtures and simulated mail. Keep real mail and automatic installation off. Verify Akeeba and remote B2 completion before an authorised persistent development install.

## Approval and evidence

Require explicit owner approval for main promotion, stable GitHub Releases, production installs, public article changes, production feed changes, real mail, commercial publication and destructive database operations. JED submissions and listing changes require separate approval. Reuse approval only within its scope.

After each iteration update the internal knowledge base and handoff with the revision, installer digest if built, tests, failures, missing checks, retained state and next step. Correct failed checks. An exception leaves an unavailable check incomplete. Keep private details out of public records.

## Browser qualification policy

Owner policy (30 December 2026): Firefox testing is OPTIONAL and LOW PRIORITY for desktop and mobile viewport coverage and release readiness. Run it only when readily available, relevant and time permits, or when explicitly requested. Do not stage Firefox, troubleshoot its startup, repeat connection attempts, or delay other work solely to obtain optional Firefox coverage. Missing Firefox-only coverage does not by itself block promotion or require a release-specific exception. Record it as unrun with the reason; never mark it passed. Use normally sandboxed supported alternatives where authorised. Preserve prior findings, supported behaviour, all other applicable required checks, confirmed-defect investigations and explicit promotion holds. Do not bypass sandboxing or infer release approval.

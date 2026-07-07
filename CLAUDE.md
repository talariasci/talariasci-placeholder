# talariasci-placeholder — operating notes

**This repo is public and has exactly one job:** keep the `talariasci`
name claimed on PyPI and npm, print the talariasci.com copy, and point
people at the private-beta signup. It is retired (archived) when the
real package ships from its own repository.

Rules:

- **Don't grow features here.** No deps, no config, no cleverness. The
  only reason to touch this repo is refreshing the embedded copy when
  talariasci.com changes (then bump the patch version in BOTH
  `python/pyproject.toml`+`__init__.py` and `npm/package.json`).
- **Copy ceiling = the live site.** Everything public here (READMEs,
  metadata, printed banner) must say nothing beyond what
  https://talariasci.com already says. No roadmap, dates, team, or
  product detail. Canonical copy source: https://talariasci.com/index.md
- **Publish:** `cd python && uv build && uv publish` (needs
  `UV_PUBLISH_TOKEN`); `cd npm && npm publish` (needs `npm login`, and
  the login session EXPIRES on this box — expect `npm whoami` → 401 and
  a per-publish `--otp=<code>` on the 2FA account; npm masks missing
  auth as `E404 PUT`, not 401 — learned 2026-07-07, tauopt-bench claim).
  Same version in both ecosystems.

Vault ops doc: `vault/Projects/Talaria Scientific/launch-setup-plan.md` §D.

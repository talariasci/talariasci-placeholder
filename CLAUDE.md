# talariasci-placeholder — operating notes

**This repo is public and has exactly one job:** keep the `talariasci`,
`tauopt`, `talaria-core`, `talaria-pde`, and `talaria-opt` names claimed on
PyPI (and `talariasci`/`tauopt` on npm; bare `talaria` on PyPI is owned by an
unrelated third party and stays untouched). The tauopt stubs moved here
2026-08-24 so their published Repository links resolve — the 0.0.1 stubs
pointed at the private engine repo, a 404 for the public. The
`talaria-{core,pde,opt}` `0.0.0.dev0` placeholders were added 2026-12-15 ahead
of the open-source release. Retired (archived) when the real packages ship
from their own repositories.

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
  Same version in both ecosystems, per name (`tauopt-python/` +
  `tauopt-npm/` publish the same way).

Vault ops doc: `vault/Projects/Talaria Scientific/launch-setup-plan.md` §D.

# Documentation sources

The single list of what `docs-review` can check, and of the repos it leaves out on
purpose. `scripts/pick.py` and `scripts/coverage.py` parse the tables below, so keep
the column order. To add a source, add a row; to drop one, delete it or move it to
"Not reviewed".

Columns:

- **repo**: `org/name` on GitHub.
- **team**: `modeling`, `climate` or `shared` (shared is included whenever either
  team is selected).
- **group**: the unit users can pick and the unit one reviewer subagent covers.
- **docs**: comma-separated paths (files or directories) holding the docs. Code
  outside these paths is what the docs are checked against.
- **nav**: how the published navigation is defined, so pages missing from it can be
  found. `mkdocs:<file>`, `myst:<file>`, `imports:<glob>` (pages imported from code),
  or `-` when there is no site.
- **published**: where readers see it.
- **audience**: who the docs are for.

## Sources

| repo | team | group | docs | nav | published | audience |
|------|------|-------|------|-----|-----------|----------|
| dhis2-chap/chap-core | modeling | core | docs, README.md | mkdocs:mkdocs.yml | https://dhis2-chap.github.io/chap-core/ (also imported into chap.dhis2.org) | DHIS2 implementers, newcomers, model developers, contributors |
| dhis2-chap/chap-site | modeling | core | docs, README.md | mkdocs:mkdocs.yml | https://chap.dhis2.org | everyone; landing page that imports chap-core docs and syncs the Modeling App user guides (see sync-config.json) |
| dhis2-chap/chap-frontend | modeling | core | apps/modeling-app/docs, README.md | imports:apps/modeling-app/docs/*.ts | in the Modeling App, and chap.dhis2.org | Modeling App users |
| dhis2-chap/chapkit | modeling | chapkit | docs, README.md | mkdocs:mkdocs.yml | https://dhis2-chap.github.io/chapkit | model developers |
| dhis2-chap/chapkit-images | modeling | chapkit | README.md | - | GitHub | model developers |
| dhis2-chap/chap-python-sdk | modeling | sdk | docs, README.md | mkdocs:mkdocs.yml | https://knutdrand.github.io/chap-python-sdk/ | model developers (Python) |
| dhis2-chap/chap_r_sdk | modeling | sdk | vignettes, README.md | - | https://dhis2-chap.github.io/chap_r_sdk/ (pkgdown) | model developers (R) |
| dhis2-chap/chap_model_template | modeling | examples | README.md | - | GitHub | model developers |
| dhis2-chap/chap_model_template_r | modeling | examples | README.md | - | GitHub | model developers |
| dhis2-chap/minimalist_example | modeling | examples | README.md | - | GitHub | newcomer model developers |
| dhis2-chap/minimalist_example_r | modeling | examples | README.md | - | GitHub | newcomer model developers |
| dhis2-chap/minimalist_example_uv | modeling | examples | README.md | - | GitHub | newcomer model developers |
| dhis2-chap/minimalist_example_renv | modeling | examples | README.md | - | GitHub | newcomer model developers |
| dhis2-chap/minimalist_multiregion | modeling | examples | README.md | - | GitHub | model developers |
| dhis2-chap/minimalist_multiregion_r | modeling | examples | README.md | - | GitHub | model developers |
| dhis2-chap/minimalist_example_lag | modeling | examples | README.md | - | GitHub | model developers |
| dhis2-chap/minimalist_example_lag_r | modeling | examples | README.md | - | GitHub | model developers |
| dhis2-chap/Minimalist_probabilistic_bayesian | modeling | examples | README.md | - | GitHub | model developers |
| dhis2-chap/Minimalist_probabilistic_non-bayesian | modeling | examples | README.md | - | GitHub | model developers |
| dhis2-chap/chapkit_minimalist_example | modeling | examples | README.md | - | GitHub | model developers |
| dhis2-chap/Assessment_example_chap_compatible | modeling | examples | README.md | - | GitHub | model developers |
| dhis2-chap/Assessment_example_singlepred | modeling | examples | README.md | - | GitHub | model developers |
| dhis2-chap/chap-workshop-python | modeling | examples | README.md | - | GitHub | workshop participants |
| dhis2-chap/chap-workshop-r | modeling | examples | README.md | - | GitHub | workshop participants |
| dhis2/open-geo-service | climate | geoservice | docs, README.md | mkdocs:mkdocs.yml | https://open-geo-service.dhis2.org/ | GeoService installers, operators and users |
| dhis2/climate-tools | climate | climate-tools | docs, README.md | myst:docs/myst.yml | https://climate-tools.dhis2.org | data engineers and data scientists working with climate data for DHIS2 |
| dhis2/climate-app | climate | climate-app | README.md | - | GitHub | DHIS2 users importing weather and climate data |
| dhis2-chap/climate-sre | shared | sre | . | - | GitHub (internal) | the team: server provisioning and operations |

## Not reviewed

Repos in `dhis2-chap`, and climate-related repos in `dhis2`, that are left out on
purpose. `coverage.py` lists every other repo there that is not in Sources, so new
repos show up in the report. Archived repos and forks are skipped without a row.

| repo | reason |
|------|--------|
| dhis2-chap/chap-first-brain | team knowledge base, not product docs; read as background (see below) |
| dhis2-chap/chap-infobase | replaced by chap-first-brain |
| dhis2-chap/user-stories | the reader journeys; reviewed by the stories reviewer |
| dhis2-chap/claude-plugins | team tooling, including this skill |
| dhis2-chap/.github | org profile |
| dhis2-chap/demo-repository | GitHub demo repo |

## Background

[dhis2-chap/chap-first-brain](https://github.com/dhis2-chap/chap-first-brain) (private)
is the team's knowledge base. It replaced chap-infobase; do not use chap-infobase.
The review reads three things from it, and reviews none of them as docs:

- `Vault-overviews/terminology.md`: the team's names for Chap and its parts and the
  working definitions of terms such as "model" and "template". The overlap reviewers
  check the docs against it. Entries marked **To confirm** are not yet agreed and are
  not used.
- `Human-input/principles.md`: what the team believes and has decided (for example
  that countries evaluate their own models, or that baseline models need no
  configuration), a synced copy of `principles.yaml` in dhis2-chap/user-stories,
  each entry marked `current` or `proposed`. The overlap reviewers check the docs
  against the `current` entries, and also say when such an entry itself looks wrong
  next to what the docs or code show. `proposed` entries are not team positions and
  are not used.
- `Human-AI-collaboration/Reports/`: earlier documentation reviews, the files whose
  names contain `qcDoc`. The journey reviewers say whether the problems those
  reports raised on their path are fixed.

Without access to the repo, the review runs without all three.

## Journeys

The reader journeys are the user stories in
[dhis2-chap/user-stories](https://github.com/dhis2-chap/user-stories), one YAML file
per domain. A story is reviewed when it is current and primary and the repo it starts
in is selected above. Add or
change journeys there, not here. The stories themselves are also reviewed: see
`reference/subagent-stories.md`.

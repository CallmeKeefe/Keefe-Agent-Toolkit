# Third-Party Notices

The current Keefe Agent Toolkit release contains **no copied third-party source files or skill folders**. The 2026-12-23 design and companion additions are independently authored procedures and link to upstream resources; they do not redistribute upstream skills, REA code, OpenAmika code, screenshots, fonts, avatars, or models.

It references independently maintained projects in [`SOURCES.md`](SOURCES.md). Those projects retain their own copyrights and licenses. The license checks recorded there do not grant permission to use any service, plugin, model, API, or hosted product outside its own terms.

If third-party files are added in a future release, this file must list:
- upstream project and exact URL;
- file paths and pinned commit/tag;
- copyright holder;
- license name and a copy of the required license/NOTICE text;
- modifications made;
- dependency or asset-specific terms, if applicable.

Do not remove upstream copyright or license notices.


## CI-only security scanner dependency

The GitHub Actions trust workflow installs NVIDIA SkillSpector from PyPI at version 2.14.0. The upstream project is licensed Apache-2.0. No SkillSpector source files are copied into this repository. The scanner and its transitive dependencies execute only in the CI runner; consult the upstream project and package metadata for current notices and dependency licenses.

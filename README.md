# Fedora RPM workspace

This repository contains RPM specs for packages maintained in a Fedora COPR repository.
The directory layout follows one package per directory. Generated RPM and rpmbuild output
is intentionally excluded from Git.

## Local builds

Requirements:

- Docker
- The matching official Fedora container image, for example `fedora:45`

List packages:

```bash
./scripts/build-rpm.sh --list
```

Validate package discovery and spec parsing:

```bash
./scripts/build-rpm.sh --check
```

Build one package:

```bash
./scripts/build-rpm.sh ./gdm-settings
```

Test the latest package RPMs in a clean Fedora container:

```bash
./scripts/test-rpm.sh ./gdm-settings
```

This verifies that DNF can resolve and install all runtime dependencies without
using the build container's state.

Pass RPM macros to spectool, build dependencies, and rpmbuild:

```bash
./scripts/build-rpm.sh ./package-directory --vars MACRO_NAME=value
```

Local builds persist in `PACKAGE/rpmbuild/`; all generated RPM files and build directories
are ignored by Git.

## COPR publication

Create a public COPR project named `fedora-rpm-packages` owned by `gandalfmagic`. Enable
the required Fedora chroots in the COPR project settings. Publish packages with COPR SCM
builds rather than by committing generated RPMs.

Install COPR CLI support on Fedora:

```bash
sudo dnf install -y copr-cli
```

Create the project:

```bash
copr-cli create fedora-rpm-packages \
  --chroot fedora-rawhide-x86_64 \
  --chroot fedora-45-x86_64
```

Configure `~/.config/copr` using an API token downloaded from the COPR API page. Do not
commit this file or add its contents to GitHub Actions logs.

The package inventory is generated from directories containing `.spec` files by
`scripts/package-matrix.py`. GitHub Actions submits changed package SCM builds after a
pull request is merged into `main`. GitHub Actions does not handle tag releases.

Install the published repository:

```bash
sudo dnf copr enable gandalfmagic/fedora-rpm-packages
sudo dnf install PACKAGE_NAME
```

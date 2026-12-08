# Fedora RPM workspace

This repository contains RPM specs for packages maintained in a Fedora COPR repository.
The directory layout follows one package per directory. Generated RPM and rpmbuild output
is intentionally excluded from Git.

## Local builds

Requirements:

- Docker
- A Docker image named `fedora-rpmbuild`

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

The package inventory is in `copr/packages.yaml`. GitHub Actions submits SCM builds after
changes to `main` and tagged releases. COPR webhooks remain the recommended automatic
rebuild path because they rebuild the affected SCM package directly.

After a GitHub repository and COPR project exist, configure the GitHub webhook using the
COPR integration URL shown in the project Settings / Integrations page. Select push events
and tag push events.

Install the published repository:

```bash
sudo dnf copr enable gandalfmagic/fedora-rpm-packages
sudo dnf install PACKAGE_NAME
```

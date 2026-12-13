%global srcname libloot

Name:           python-%{srcname}
Version:        0.29.8
Release:        1%{?dist}
Summary:        Experimental Python wrapper for libloot

SourceLicense:  GPL-3.0-or-later
License:        GPL-3.0-only AND (Apache-2.0 OR MIT) AND BSD-3-Clause AND MPL-2.0 AND Zlib
URL:            https://loot.github.io
Source0:        https://github.com/loot/%{srcname}/archive/%{version}.tar.gz#/python-%{srcname}-%{version}.tar.gz

BuildRequires:  cargo
BuildRequires:  maturin
BuildRequires:  python3-devel


%description
libloot is an experimental Python wrapper around the libloot Rust
implementation.


%package -n python3-%{srcname}
Summary:        %{summary}


%description -n python3-%{srcname}
libloot is an experimental Python wrapper around the libloot Rust
implementation.


%prep
%autosetup -n %{srcname}-%{version}
pushd python >/dev/null
export RUSTUP_TOOLCHAIN=stable
export CARGO_TARGET_DIR=target
cargo fetch --locked
popd >/dev/null


%generate_buildrequires
pushd python >/dev/null
%pyproject_buildrequires
popd >/dev/null


%build
pushd python >/dev/null
export RUSTUP_TOOLCHAIN=stable
export CARGO_TARGET_DIR=target
export RUSTFLAGS='%{build_rustflags}'
%pyproject_wheel
cargo tree --frozen --all-features \
  --edges=no-build,no-dev,no-proc-macro \
  --prefix=none --format '{p}: {l}' \
  > ../LICENSE.dependencies
popd >/dev/null


%install
pushd python >/dev/null
%pyproject_install
%pyproject_save_files loot
popd >/dev/null
source_root="$PWD"
find %{buildroot} -type f -name '*.cyclonedx.json' \
  -exec sed -i "s|${source_root}|/build|g" {} +


%check
pushd python >/dev/null
%pyproject_check_import
popd >/dev/null


%files -n python3-%{srcname} -f %{pyproject_files}
%license LICENSE LICENSE.dependencies
%doc python/README.md


%changelog
* Sun Dec 13 2026 Yuri Bugelli <yuri@yuribugelli.it> - 0.29.8-1
- Initial package (converted from Arch Linux PKGBUILD)

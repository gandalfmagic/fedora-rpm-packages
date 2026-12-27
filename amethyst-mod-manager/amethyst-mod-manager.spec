%global app_id io.github.Amethyst.ModManager

Name:           amethyst-mod-manager
Version:        2.6.6
Release:        1%{?dist}
Summary:        Linux-native mod manager for a variety of games

SourceLicense:  GPL-3.0-or-later
License:        GPL-3.0-or-later AND (Apache-2.0 OR MIT) AND Apache-2.0 WITH LLVM-exception AND MPL-2.0-or-later AND Unicode-3.0 AND Zlib
URL:            https://github.com/ChrisDKN/Amethyst-Mod-Manager
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildRequires:  appstream
BuildRequires:  cargo
BuildRequires:  gcc
BuildRequires:  glib2-devel
BuildRequires:  meson
BuildRequires:  python3-devel
BuildRequires:  pkgconfig(sqlite3)

Requires:       python3
Requires:       python3-bsdiff4
Requires:       python3-certifi
Requires:       python3-cryptography
Requires:       python3-gobject
Requires:       python3-jeepney
Requires:       python3-keyring
Requires:       python3-libloot
Requires:       python3-lz4
Requires:       python3-msgpack
Requires:       python3-pillow
Requires:       python3-py7zr
Requires:       python3-pyside6
Requires:       python3-rarfile
Requires:       python3-requests
Requires:       python3-secretstorage
Requires:       python3-shiboken6
Requires:       python3-zstandard

Suggests:       kdialog
Suggests:       zenity


%description
Amethyst Mod Manager is a Linux-native application for installing, ordering,
and deploying game mods, with support for profiles, collections, installers,
load-order sorting, and multiple mod repositories.


%prep
%autosetup -n Amethyst-Mod-Manager-%{version} -p1
pushd native/amethyst_filegraph >/dev/null

# https://github.com/ChrisDKN/Amethyst-Mod-Manager/issues/442#issuecomment-5483308285
export LIBSQLITE3_SYS_USE_PKG_CONFIG=1

export RUSTUP_TOOLCHAIN=stable
export CARGO_TARGET_DIR=target
cargo fetch --locked
popd >/dev/null


%build
pushd native/amethyst_filegraph >/dev/null

# https://github.com/ChrisDKN/Amethyst-Mod-Manager/issues/442#issuecomment-5483308285
export LIBSQLITE3_SYS_USE_PKG_CONFIG=1

export RUSTUP_TOOLCHAIN=stable
export CARGO_TARGET_DIR=target
RUSTFLAGS='%{build_rustflags}' cargo build --frozen --release --all-features
cargo tree --frozen --all-features \
  --edges=no-build,no-dev,no-proc-macro \
  --prefix=none --format '{p}: {l}' \
  > ../../LICENSE.dependencies
install -Dpm 0755 target/release/libamethyst_filegraph.so ../../src/amethyst_filegraph.abi3.so
popd >/dev/null

%meson
%meson_build


%install
%meson_install
install -Dpm 0644 Changelog.txt \
  %{buildroot}%{_datadir}/doc/Amethyst-Mod-Manager/Changelog.txt
install -Dpm 0644 LICENSE.dependencies \
  %{buildroot}%{_datadir}/licenses/Amethyst-Mod-Manager/LICENSE.dependencies

mv %{buildroot}%{python3_sitelib} %{buildroot}%{python3_sitelib}.temp
mkdir -p %{buildroot}%{python3_sitelib}/%{name}
mv %{buildroot}%{python3_sitelib}.temp/* %{buildroot}%{python3_sitelib}/%{name}/
rmdir %{buildroot}%{python3_sitelib}.temp
printf '%s\n' '%{name}' > %{buildroot}%{python3_sitelib}/%{name}.pth

cat > %{buildroot}%{_bindir}/%{name} <<'EOF'
#!/bin/sh
exec %{python3} -m %{name}.run_qt "$@"
EOF
cat > %{buildroot}%{_bindir}/%{name}-cli <<'EOF'
#!/bin/sh
exec %{python3} -m %{name}.cli "$@"
EOF
chmod 0755 %{buildroot}%{_bindir}/%{name}{,-cli}

%py_byte_compile %{python3} %{buildroot}%{python3_sitelib}/%{name}/


%check
pushd native/amethyst_filegraph >/dev/null

# https://github.com/ChrisDKN/Amethyst-Mod-Manager/issues/442#issuecomment-5483308285
export LIBSQLITE3_SYS_USE_PKG_CONFIG=1

export RUSTUP_TOOLCHAIN=stable
export CARGO_TARGET_DIR=target
cargo test --frozen --release --all-features
popd >/dev/null
%meson_test


%files
%license %{_datadir}/licenses/Amethyst-Mod-Manager/LICENSE
%license %{_datadir}/licenses/Amethyst-Mod-Manager/LICENSE.dependencies
%doc %{_datadir}/doc/Amethyst-Mod-Manager/README.md
%doc %{_datadir}/doc/Amethyst-Mod-Manager/Changelog.txt
%doc %{_datadir}/doc/Amethyst-Mod-Manager/headless.md
%doc %{_datadir}/doc/Amethyst-Mod-Manager/manager-plugins.md
%{_bindir}/%{name}
%{_bindir}/%{name}-cli
%{python3_sitelib}/%{name}/
%{python3_sitelib}/%{name}.pth
%{_datadir}/applications/%{app_id}.desktop
%{_datadir}/icons/hicolor/256x256/apps/%{app_id}.png
%{_metainfodir}/%{app_id}.metainfo.xml


%changelog
* Sun Dec 27 2026 Yuri Bugelli <yuri@yuribugelli.it> - 2.6.6-1
- Update to 2.6.6

* Sun Dec 13 2026 Yuri Bugelli <yuri@yuribugelli.it> - 2.6.5-1
- Initial package (converted from Arch Linux PKGBUILD)

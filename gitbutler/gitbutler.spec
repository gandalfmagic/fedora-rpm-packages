%global app_id com.gitbutler.app

Name:           gitbutler
Version:        0.23.7
Release:        1%{?dist}
Summary:        Version control client backed by Git

License:        LicenseRef-FSL-1.1-MIT
URL:            https://github.com/gitbutlerapp/gitbutler
Source0:        %{url}/archive/release%%2F%{version}/gitbutler-release-%{version}.tar.gz

BuildRequires:  appstream
BuildRequires:  cargo
BuildRequires:  cmake
BuildRequires:  desktop-file-utils
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  jq
BuildRequires:  nodejs
BuildRequires:  openssl-devel
BuildRequires:  pnpm
BuildRequires:  pkgconfig(gdk-pixbuf-2.0)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(gobject-2.0)
BuildRequires:  pkgconfig(gtk4)
BuildRequires:  pkgconfig(libgit2)
BuildRequires:  pkgconfig(webkit2gtk-4.1)

Requires:       glib2
Requires:       gtk4
Requires:       hicolor-icon-theme
Requires:       openssl-libs
Requires:       webkit2gtk4.1

ExclusiveArch:  x86_64


%description
GitButler is a Git-based version control client for Linux, macOS, and Windows.
It provides virtual branches, parallel workflows, and a graphical interface
built with Tauri and Svelte.


%prep
%autosetup -n gitbutler-release-%{version} -p1
export CARGO_TARGET_DIR="$PWD/target"
cargo fetch --locked --target "$(rustc --print host-tuple)"


%build
export RUSTC_BOOTSTRAP=1
export CFLAGS="%{build_cflags}"
export CXXFLAGS="%{build_cxxflags}"
export LDFLAGS="$(echo '%{build_ldflags}' | sed -e 's|-specs=/usr/lib/rpm/redhat/redhat-hardened-ld-errors||g' -e 's|-specs=/usr/lib/rpm/redhat/redhat-hardened-ld||g')"
export RUSTFLAGS="%{build_rustflags} -Clink-arg=-Wl,-z,relro -Clink-arg=-Wl,-z,now --cfg tokio_unstable"
export CARGO_TARGET_DIR="$PWD/target"
export OPENSSL_NO_VENDOR=true
export TURBO_TELEMETRY_DISABLED=1
export CHANNEL=release

pnpm install --frozen-lockfile

jq -s '.[0] * .[1] |
      (.build.beforeBuildCommand |= "") |
      (.bundle.createUpdaterArtifacts |= false) |
      (.bundle.targets |= []) |
      del(.bundle.linux) |
      (.version |= $pkgver) |
      (.bundle.externalBin |= [])' \
  --arg pkgver "%{version}" \
  crates/gitbutler-tauri/tauri.conf.json \
  crates/gitbutler-tauri/tauri.conf.release.json \
  > crates/gitbutler-tauri/tauri.conf.json.tmp
mv crates/gitbutler-tauri/tauri.conf.json.tmp crates/gitbutler-tauri/tauri.conf.json

pnpm -r --if-present --workspace-concurrency=1 run package
pnpm --filter @gitbutler/desktop run build -- --mode production

HOST_TUPLE="$(rustc --print host-tuple)"
touch "crates/gitbutler-tauri/but-${HOST_TUPLE}" "crates/gitbutler-tauri/gitbutler-git-askpass-${HOST_TUPLE}"

cargo build --frozen --release \
  --features packaged-but-distribution,disable-auto-updates \
  -p gitbutler-tauri -p gitbutler-git -p but

for bin in target/release/{but,gitbutler-git-askpass}; do
  cp -av "$bin" "crates/gitbutler-tauri/${bin##*/}-${HOST_TUPLE}"
done


%install
install -Dpm 0755 target/release/gitbutler-tauri \
  %{buildroot}%{_bindir}/gitbutler
install -Dpm 0755 target/release/gitbutler-git-askpass \
  %{buildroot}%{_bindir}/gitbutler-git-askpass
install -Dpm 0755 target/release/but \
  %{buildroot}%{_bindir}/but

install -Dpm 0644 crates/gitbutler-tauri/icons/release/32x32.png \
  %{buildroot}%{_datadir}/icons/hicolor/32x32/apps/%{app_id}.png
install -Dpm 0644 crates/gitbutler-tauri/icons/release/128x128.png \
  %{buildroot}%{_datadir}/icons/hicolor/128x128/apps/%{app_id}.png
install -Dpm 0644 crates/gitbutler-tauri/icons/release/128x128@2x.png \
  %{buildroot}%{_datadir}/icons/hicolor/256x256/apps/%{app_id}.png

mkdir -p %{buildroot}%{_datadir}/applications
cat > %{buildroot}%{_datadir}/applications/%{app_id}.desktop <<'EOF'
[Desktop Entry]
Name=GitButler
Comment=Git-backed version control client
Exec=gitbutler
Icon=com.gitbutler.app
Terminal=false
Type=Application
Categories=Development;
StartupNotify=true
EOF

install -Dpm 0644 crates/gitbutler-tauri/com.gitbutler.gitbutler.metainfo.xml \
  %{buildroot}%{_metainfodir}/%{app_id}.metainfo.xml
sed -i 's/com\.gitbutler\.gitbutler/com.gitbutler.app/g' \
  %{buildroot}%{_metainfodir}/%{app_id}.metainfo.xml


%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{app_id}.desktop
appstreamcli validate --no-net --explain \
  %{buildroot}%{_metainfodir}/%{app_id}.metainfo.xml


%files
%license LICENSE.md
%{_bindir}/gitbutler
%{_bindir}/gitbutler-git-askpass
%{_bindir}/but
%{_datadir}/applications/%{app_id}.desktop
%{_datadir}/icons/hicolor/*/apps/*
%{_metainfodir}/%{app_id}.metainfo.xml


%changelog
* Sun Dec 27 2026 Yuri Bugelli <yuri@yuribugelli.it> - 0.23.7-1
- Update to 0.23.7

* Sun Dec 13 2026 Yuri Bugelli <yuri@yuribugelli.it> - 0.23.5-1
- Initial package (converted from Arch Linux PKGBUILD)

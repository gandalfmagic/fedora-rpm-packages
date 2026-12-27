%ifarch aarch64
    %global _lto_cflags %nil
%endif

# Telegram Desktop's constants...
%global appname tdesktop

# Reducing debuginfo verbosity...
%global optflags %(echo %{optflags} | sed 's/-g /-g1 /')

# Last version containig cmake dependencies
%global _last_full_release 7.5.4

Name:    telegram-desktop
Version: 7.5.4
Release: %autorelease

# Application and 3rd-party modules licensing:
# * Telegram Desktop - GPL-3.0-or-later with OpenSSL exception -- main tarball;
# * tg_owt - BSD-3-Clause AND BSD-2-Clause AND Apache-2.0 AND MIT AND LicenseRef-Fedora-Public-Domain -- static dependency;
# * rlottie - LGPL-2.1-or-later AND FTL AND BSD-3-Clause -- static dependency;
# * cld3  - Apache-2.0 -- static dependency;
# * qt_functions.cpp - LGPL-3.0-only -- build-time dependency;
# * open-sans-fonts  - Apache-2.0 -- bundled font;
# * vazirmatn-fonts - OFL-1.1 -- bundled font.
License: GPL-3.0-or-later AND BSD-3-Clause AND BSD-2-Clause AND Apache-2.0 AND MIT AND LicenseRef-Fedora-Public-Domain AND LGPL-2.1-or-later AND FTL AND LGPL-3.0-only AND OFL-1.1
URL: https://github.com/telegramdesktop/%{appname}
Summary: Telegram Desktop official messaging app
Source0: %{url}/releases/download/v%{_last_full_release}/tdesktop-%{_last_full_release}-full.tar.gz
Source1: prepare-wallet-engine.py
Source2: prepare-tg-owt.py
Source3: tg-owt-vp9.patch
Source4: metainfo.patch

Patch0: findprotobuf_fix.patch
Patch1: svt-av1-api.patch
Patch2: metainfo.patch

# Telegram Desktop require more than 8 GB of RAM on linking stage.
# Disabling all low-memory architectures.
ExclusiveArch: x86_64 aarch64

BuildRequires: cmake(Microsoft.GSL)
BuildRequires: cmake(OpenAL)
BuildRequires: cmake(Qt6Concurrent)
BuildRequires: cmake(Qt6Core)
BuildRequires: cmake(Qt6Core5Compat)
BuildRequires: cmake(Qt6DBus)
BuildRequires: cmake(Qt6Gui)
BuildRequires: cmake(Qt6Network)
BuildRequires: cmake(Qt6OpenGL)
BuildRequires: cmake(Qt6OpenGLWidgets)
BuildRequires: cmake(Qt6Svg)
BuildRequires: cmake(Qt6WaylandClient)
BuildRequires: cmake(Qt6Widgets)
BuildRequires: cmake(fmt)
BuildRequires: cmake(range-v3)
BuildRequires: cmake(tl-expected)
BuildRequires: cmake(ada)

BuildRequires: pkgconfig(alsa)
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(glibmm-2.68) >= 2.76.0
BuildRequires: pkgconfig(gobject-2.0)
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: pkgconfig(hunspell)
BuildRequires: pkgconfig(jemalloc)
BuildRequires: pkgconfig(libavcodec)
BuildRequires: pkgconfig(libavfilter)
BuildRequires: pkgconfig(libavformat)
BuildRequires: pkgconfig(libavutil)
BuildRequires: pkgconfig(libcrypto)
BuildRequires: pkgconfig(liblz4)
BuildRequires: pkgconfig(liblzma)
BuildRequires: pkgconfig(libpulse)
BuildRequires: pkgconfig(libswresample)
BuildRequires: pkgconfig(libswscale)
BuildRequires: pkgconfig(libxxhash)
BuildRequires: pkgconfig(opus)
BuildRequires: pkgconfig(protobuf)
BuildRequires: pkgconfig(protobuf-lite)
BuildRequires: pkgconfig(rnnoise)
# Bundled tlottie is built from upstream in %prep.
# BuildRequires: pkgconfig(tlottie)
BuildRequires: pkgconfig(vpx)
BuildRequires: pkgconfig(wayland-client)
BuildRequires: pkgconfig(webkitgtk-6.0)
BuildRequires: pkgconfig(xcb)
BuildRequires: pkgconfig(xcb-keysyms)
BuildRequires: pkgconfig(xcb-record)
BuildRequires: pkgconfig(xcb-screensaver)

BuildRequires: boost-devel
BuildRequires: desktop-file-utils
BuildRequires: ffmpeg-devel
BuildRequires: gcc
BuildRequires: gcc-c++
BuildRequires: appstream
BuildRequires: libatomic
# Build fails if it's installed, build uses internal TMC.
#BuildRequires: libdispatch-devel
BuildRequires: libqrcodegencpp-devel
BuildRequires: libstdc++-devel
BuildRequires: minizip-compat-devel
BuildRequires: ninja-build
BuildRequires: python3
BuildRequires: qt6-qtbase-private-devel
BuildRequires: qt6-qtbase-static
BuildRequires: pkgconfig(openh264)
BuildRequires: cmake(KF6CoreAddons)
BuildRequires: cmake(tde2e)
BuildRequires: abseil-cpp-devel
BuildRequires: libdav1d-devel
BuildRequires: libjpeg-turbo-devel
BuildRequires: libdrm-devel
BuildRequires: libsrtp-devel
BuildRequires: mesa-libgbm-devel
BuildRequires: mesa-libGL-devel
BuildRequires: pipewire-devel
BuildRequires: svt-av1-devel
BuildRequires: libX11-devel
BuildRequires: libXcomposite-devel
BuildRequires: libXdamage-devel
BuildRequires: libXext-devel
BuildRequires: libXfixes-devel
BuildRequires: libXrandr-devel
BuildRequires: libXrender-devel
BuildRequires: libXtst-devel
BuildRequires: libxkbcommon-devel
BuildRequires: cargo
BuildRequires: rust
BuildRequires: rust-src
BuildRequires: git

Requires: hicolor-icon-theme
Requires: qt6-qtimageformats%{?_isa}
Requires: webkitgtk6.0%{?_isa}

# Short alias for the main package...
Provides: telegram = %{?epoch:%{epoch}:}%{version}-%{release}
Provides: telegram%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}

# Virtual provides for bundled libraries...
Provides: bundled(cld3) = 3.0.13~gitb48dc46
Provides: bundled(kf5-kcoreaddons) = 5.106.0
Provides: bundled(libtgvoip) = 2.4.4~git7c46f4c
Provides: bundled(open-sans-fonts) = 1.10
Provides: bundled(plasma-wayland-protocols) = 1.6.0
Provides: bundled(rlottie) = 0~git8c69fc2
Provides: bundled(vazirmatn-fonts) = 27.2.2
Provides: bundled(cppgir) = 0~git69ef481c
Provides: bundled(minizip) = 1.2.13
Provides: bundled(tg_owt) = b0f60203a4348eb4062346a18276170a499f9234
Provides: bundled(wallet-engine) = e59e0d89d7ee90c388bf36e3334c5b276f396697
Provides: bundled(tlottie) = 92df98dc209bc39b1e567ec74a8c86a0af5239de
Provides: bundled(tinyasr) = e034289132667fa8e87dd8d474a4dc59d447b2dc
Provides: bundled(tinylid) = dc720ee2289ff0cbf5959a888294be1b928ac072
Provides: bundled(tmath) = 07d318749f99f6fb876d94191fb816595eb32eb3
Provides: bundled(tmarkdown) = dd7cf4866be733acc1e22becc257143f4720c198

%description
Telegram is a messaging app with a focus on speed and security, it’s super
fast, simple and free. You can use Telegram on all your devices at the same
time — your messages sync seamlessly across any number of your phones,
tablets or computers.

With Telegram, you can send messages, photos, videos and files of any type
(doc, zip, mp3, etc), as well as create groups for up to 50,000 people or
channels for broadcasting to unlimited audiences. You can write to your
phone contacts and find people by their usernames. As a result, Telegram is
like SMS and email combined — and can take care of all your personal or
business messaging needs.

%prep
# Select the source layout. Older versions are rejected because this spec is
# tied to the submodule state in the latest full source release.
%if %{lua:print(rpm.vercmp(rpm.expand("%{version}"), rpm.expand("%{_last_full_release}")) < 0 and 1 or 0)}
%{error:Telegram Desktop version %{version} is older than the configured full source release %{_last_full_release}}
%endif

# When the requested version matches the full source release, unpack and patch
# that archive normally.
%if %{lua:print(rpm.vercmp(rpm.expand("%{version}"), rpm.expand("%{_last_full_release}")) == 0 and 1 or 0)}
%autosetup -n tdesktop-%{version}-full -p1 -a0
%else
# Newer releases do not publish a full source archive and Source0 is not a
# complete source tree: its submodules are placeholders and several submodule
# revisions differ from the last full release. Clone the exact tag recursively
# so every submodule is restored to the revision recorded by that tag.
git clone --recursive --depth 1 --branch v%{version} %{url}.git tdesktop-%{version}
%setup -q -T -D -n tdesktop-%{version}
%autopatch -p1
%endif

# Use Fedora copies of libraries where possible. Keep minizip bundled because
# Telegram requires its compatibility API.
rm -rf Telegram/ThirdParty/{QR,expected,fcitx-qt5,fcitx5-qt,hime,hunspell,jemalloc,kimageformats,lz4,nimf,range-v3,xxHash}

# OpenSSL 4 does not provide the deprecated engine header used by this source.
sed -i "/#include <openssl\/engine.h>/d" Telegram/SourceFiles/core/utils.cpp

# Prepare the Rust-only source components in Telegram's expected source layout.
pushd Telegram/ThirdParty >/dev/null
# Resolve the private Qt version used by upstream staging scripts.
QT="$(rpm -E '%{qt6_qtbase}' 2>/dev/null || true)"
[[ -n "$QT" ]] || QT="$(rpm -q --qf '%{VERSION}' qt6-qtbase-private-devel | cut -d. -f1-3)"
export QT
python3 ../build/prepare/prepare.py silent tlottie tinyasr tinylid tmath tmarkdown

# Upstream stages the Rust components in Libraries; CMake searches them in
# Telegram/ThirdParty, so copy the completed checkouts into that layout.
for dep in tlottie tinyasr tinylid tmath tmarkdown; do
  cp -a "../../../Libraries/${dep}" "./${dep}"
done

# Fetch the pinned wallet-engine revision and apply Fedora's source patch.
python3 %{SOURCE1} \
  "$PWD" \
  "$PWD/../build/prepare/prepare.py" \
  "$PWD/patches/wallet-engine.patch"
popd >/dev/null

%build
# Export Fedora compiler, linker, and Rust flags to builds that do not use
# CMake macros directly.
export CFLAGS="%{build_cflags}"
export CXXFLAGS="%{build_cxxflags}"
export LDFLAGS="%{build_ldflags}"
export RUSTFLAGS="%{build_rustflags} -Clink-arg=-Wl,-z,relro -Clink-arg=-Wl,-z,now"
export CARGO_BUILD_JOBS="%{?_smp_build_ncpus}"
export RPM_BUILD_NCPUS="%{?_smp_build_ncpus}"

# Build the pinned tg_owt checkout and install it to the staged prefix used
# by the main CMake configure step.
python3 %{SOURCE2} \
  "$PWD/Telegram/build/prepare/prepare.py" \
  "$PWD/Telegram/ThirdParty/tg-owt-src" \
  "$PWD/Telegram/ThirdParty/tg-owt-prefix" \
  "%{SOURCE3}"

# Assemble the umbrella Rust crate. The individual Rust libraries are static
# components of one tdesktop_rust archive.
pushd Telegram/ThirdParty >/dev/null
mkdir -p tdesktop_rust/{src,lib,include/{tinyasr,tinylid,tlottie,tmath,tmarkdown}}
cp patches/tdesktop_rust/Cargo.toml patches/tdesktop_rust/Cargo.lock tdesktop_rust/
printf 'pub use ::tlottie;\npub use ::wallet_engine;\npub use ::tinyasr;\npub use ::tinylid;\npub use ::tmath_c;\npub use ::tmarkdown_c;\n' \
  > tdesktop_rust/src/lib.rs

# Build and stage the single static Rust archive for CMake discovery.
pushd tdesktop_rust >/dev/null
cargo rustc --locked --release \
  --crate-type staticlib --crate-type cdylib \
  --config "profile.release.opt-level='z'" \
  --config "profile.release.lto='thin'" \
  --config "profile.release.codegen-units=1" \
  --config "profile.release.panic='unwind'" \
  --config "profile.release.package.tlottie.opt-level=3" \
  --config "profile.release.package.tinyasr.opt-level=3" \
  --config "profile.release.package.tinylid.opt-level=3" \
  --config "profile.release.package.tmath.opt-level=3" \
  --config "profile.release.package.tmarkdown.opt-level=3" \
  -- --print native-static-libs
cp target/release/libtdesktop_rust.a lib/
popd >/dev/null

# Build wallet-engine separately because it produces the generated C++
# binding source that is staged beside the umbrella Rust archive.
pushd wallet-engine >/dev/null
cargo build --locked --release
mkdir -p "$PWD/../tdesktop_rust/include/wallet_engine"
cargo run --locked --manifest-path bindgen/cpp/bindgen/Cargo.toml -- \
  --library target/release/libwallet_engine.so \
  --out-dir "$PWD/../tdesktop_rust/include/wallet_engine"
popd >/dev/null

# Stage public headers and replay sources expected by the main CMake targets.
cp tinyasr/include/tinyasr.h tdesktop_rust/include/tinyasr/
cp tinylid/include/tinylid.h tdesktop_rust/include/tinylid/
cp tlottie/include/tlottie.h tdesktop_rust/include/tlottie/
cp tmath/include/tmath.h tdesktop_rust/include/tmath/
cp -a tmath/replay/. tdesktop_rust/include/tmath/
cp tmarkdown/include/tmarkdown.h tdesktop_rust/include/tmarkdown/
popd >/dev/null

# Configure Telegram against Fedora packaged libraries and the locally staged
# tg_owt and Rust dependencies.
%cmake \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_AR=%{_bindir}/gcc-ar \
  -DCMAKE_RANLIB=%{_bindir}/gcc-ranlib \
  -DCMAKE_NM=%{_bindir}/gcc-nm \
  -DCMAKE_LIBRARY_PATH=%{_builddir}/%{buildsubdir}/Telegram/ThirdParty/tdesktop_rust/lib \
  -DCMAKE_INCLUDE_PATH=%{_builddir}/%{buildsubdir}/Telegram/ThirdParty/tdesktop_rust/include \
  -DCMAKE_PREFIX_PATH=%{_builddir}/%{buildsubdir}/Telegram/ThirdParty/tg-owt-prefix \
  -DTDESKTOP_API_ID=611335 \
  -DTDESKTOP_API_HASH=d524b414d21f4d37f08684c1df41ac9c \
  -DDESKTOP_APP_USE_PACKAGED:BOOL=ON \
  -DDESKTOP_APP_USE_PACKAGED_FONTS:BOOL=OFF \
  -DDESKTOP_APP_DISABLE_WAYLAND_INTEGRATION:BOOL=OFF \
  -DDESKTOP_APP_DISABLE_X11_INTEGRATION:BOOL=OFF \
  -DDESKTOP_APP_DISABLE_CRASH_REPORTS:BOOL=ON \
  -DDESKTOP_APP_DISABLE_QT_PLUGINS:BOOL=ON

%cmake_build

%install
%cmake_install

%check
appstreamcli validate --no-net --explain %{buildroot}%{_metainfodir}/*.metainfo.xml
desktop-file-validate %{buildroot}%{_datadir}/applications/*.desktop

%files
%doc README.md changelog.txt
%license LICENSE LEGAL
%{_bindir}/Telegram
%{_libexecdir}/TelegramDesktop/TelegramWidgetHelper
%{_datadir}/applications/*.desktop
%{_datadir}/icons/hicolor/*/apps/*.png
%{_datadir}/icons/hicolor/*/apps/*.svg
%{_datadir}/dbus-1/services/org.telegram.desktop.service
%{_metainfodir}/*.metainfo.xml

%changelog
* Sun Dec 27 2026 Yuri Bugelli <yuri@yuribugelli.it> - 7.5.4-1
- Update to 7.5.4

* Sun Dec 13 2026 Yuri Bugelli <yuri@yuribugelli.it> - 7.5.3-1
- Update to 7.5.3
- Select Telegram full source archives by the last full release variable

* Thu Oct 15 2026 Leigh Scott <leigh123linux@gmail.com> - 7.2.10-1
- Update to 7.2.10

* Thu Sep 17 2026 Leigh Scott <leigh123linux@gmail.com> - 7.2.5-2
- Rebuild for f45 ffmpeg9

* Sun Sep 06 2026 Leigh Scott <leigh123linux@gmail.com> - 7.2.5-1
- 7.2.5

* Sat Aug 22 2026 Leigh Scott <leigh123linux@gmail.com> - 7.1.1-2
- fix patch

* Sat Aug 22 2026 Leigh Scott <leigh123linux@gmail.com> - 7.1.1-1
- 7.1.1

* Sat Aug 22 2026 Leigh Scott <leigh123linux@gmail.com> - 7.0.9-1
- 7.0.9

* Sun Aug 02 2026 Leigh Scott <leigh123linux@gmail.com> - 7.0.6-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_45_Mass_Rebuild

* Tue Jul 28 2026 Steve Cossette <farchord@gmail.com> - 7.0.6-1
- 7.0.6

* Thu Jul 16 2026 Steve Cossette <farchord@gmail.com> - 7.0.1-1
- 7.0.1

* Fri Jul 10 2026 Leigh Scott <leigh123linux@gmail.com> - 6.9.3-3
- Use the same fix for all arch

* Fri Jul 10 2026 Leigh Scott <leigh123linux@gmail.com> - 6.9.3-2
- Fix aarch64 build failure

* Fri Jul 10 2026 Leigh Scott <leigh123linux@gmail.com> - 6.9.3-1
- Update to 6.9.3

* Wed May 20 2026 Leigh Scott <leigh123linux@gmail.com> - 6.8.2-3
- Rebuild for qt6

* Tue May 12 2026 Leigh Scott <leigh123linux@gmail.com> - 6.8.2-2
- drop patch

* Tue May 12 2026 Leigh Scott <leigh123linux@gmail.com> - 6.8.2-1
- Update to 6.8.2

* Fri May 08 2026 Leigh Scott <leigh123linux@gmail.com> - 6.8.1-1
- Update to 6.8.1

* Fri May 08 2026 Leigh Scott <leigh123linux@gmail.com> - 6.8.0-1
- Update to 6.8.0

* Sat Apr 25 2026 Leigh Scott <leigh123linux@gmail.com> - 6.7.8-1
- Update to 6.7.8

* Fri Apr 17 2026 Nicolas Chauvet <kwizart@gmail.com> - 6.7.6-1
- Update to 6.7.6

* Fri Mar 20 2026 Nicolas Chauvet <kwizart@gmail.com> - 6.6.1-3
- Rebuilt for libvpx-1.16.0

* Tue Mar 03 2026 Leigh Scott <leigh123linux@gmail.com> - 6.6.1-2
- Fix gcc16 build issue

* Tue Mar 03 2026 Vasiliy Glazov <v.glazov@1440.space> - 6.6.1-1
- Update to 6.6.1

* Sat Feb 28 2026 Vasiliy Glazov <v.glazov@1440.space> - 6.4.2-3
- Rebuilt for new Qt.

* Mon Feb 02 2026 Sérgio M. Basto <sergio@serjux.com> - 6.4.2-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_44_Mass_Rebuild

* Mon Jan 12 2026 Vasiliy Glazov <v.glazov@1440.space> - 6.4.2-1
- Update to 6.4.2.

* Wed Dec 24 2025 Vasiliy Glazov <v.glazov@1440.space> - 6.3.10-2
- Update to 6.3.10.

* Wed Dec 24 2025 Vasiliy Glazov <v.glazov@1440.space> - 6.3.10-1
- Update to 6.3.10.

* Tue Dec 16 2025 Vasiliy Glazov <v.glazov@1440.space> - 6.3.9-1
- Update to 6.3.9.

* Sat Dec 06 2025 Vasiliy Glazov <v.glazov@1440.space> - 6.3.6-1
- Update  to 6.3.6.

* Thu Nov 27 2025 Vasiliy Glazov <v.glazov@1440.space> - 6.3.4-1
- Update to 6.3.4.

* Fri Nov 21 2025 Vasiliy Glazov <v.glazov@1440.space> - 6.3.2-1
- Update to 6.3.2.

* Mon Nov 17 2025 Vasiliy Glazov <v.glazov@1440.space> - 6.3.1-1
- Update to 6.3.1.

* Sat Nov 15 2025 Vasiliy Glazov <v.glazov@1440.space> - 6.3.0-1
- Update to 6.3.0.

* Thu Nov 06 2025 Leigh Scott <leigh123linux@gmail.com> - 6.2.4-3
- Rebuild for ffmpeg-8.0

* Mon Nov 03 2025 Vasiliy Glazov <v.glazov@1440.space> - 6.2.4-2
- Rebuild for new Qt.

* Thu Oct 23 2025 Vasiliy Glazov <v.glazov@1440.space> - 6.2.4-1
- Update to 6.2.4.

* Mon Oct 13 2025 Vasiliy Glazov <v.glazov@1440.space> - 6.2.3-1
- Update to 6.2.3.

* Tue Oct 07 2025 Vasiliy Glazov <v.glazov@1440.space> - 6.1.4-1
- Update to 6.1.4.

* Mon Sep 08 2025 Vasiliy Glazov <v.glazov@1440.space> - 6.1.3-1
- Update to 6.1.3.

* Fri Sep 05 2025 Vasiliy Glazov <v.glazov@1440.space> - 6.1.2-1
- Update to 6.1.2.

* Tue Sep 02 2025 Vasiliy Glazov <v.glazov@1440.space> - 6.1.1-1
- Update to 6.1.1.

* Mon Sep 01 2025 Vasiliy Glazov <v.glazov@1440.space> - 6.1.0-1
- Update to 6.1.0.

* Fri Aug 22 2025 Vasiliy Glazov <v.glazov@1440.space> - 6.0.3-1
- Update to 6.0.3.

* Wed Aug 06 2025 Vasiliy Glazov <v.glazov@1440.space> - 6.0.2-1
- Update to 6.0.2.

* Sun Jul 27 2025 Sérgio M. Basto <sergio@serjux.com> - 5.14.2-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_43_Mass_Rebuild

* Sat May 10 2025 Vasiliy Glazov <v.glazov@1440.space> - 5.14.2-1
- Update to 5.14.2.

* Sat May 03 2025 Leigh Scott <leigh123linux@gmail.com> - 5.14.1-2
- Remove "Fix build with Qt 6.9"

* Sat May 03 2025 Vasiliy Glazov <v.glazov@1440.space> - 5.14.1-1
- Update to 5.14.1.

* Sat Apr 26 2025 Leigh Scott <leigh123linux@gmail.com> - 5.13.1-3
- Fix build with Qt 6.9

* Wed Apr 09 2025 Vasiliy Glazov <v.glazov@1440.space> - 5.13.1-2
- Rebuild for new Qt6.

* Thu Mar 27 2025 Vasiliy Glazov <v.glazov@1440.space> - 5.13.1-1
- Update to 5.13.1.

* Fri Mar 21 2025 Vasiliy Glazov <v.glazov@1440.space> - 5.12.6-1
- Update to 5.12.6.

* Thu Mar 20 2025 Vasiliy Glazov <v.glazov@1440.space> - 5.12.5-1
- Update to 5.12.5.

* Mon Mar 10 2025 Vasiliy Glazov <v.glazov@1440.space> - 5.12.3-1
- Update to 5.12.3.

* Sun Mar 09 2025 Vasiliy Glazov <v.glazov@1440.space> - 5.12.1-1
- Update to 5.12.1.

* Fri Feb 14 2025 Vasiliy Glazov <v.glazov@1440.space> - 5.11.1-1
- Update to 5.11.1.

* Fri Jan 31 2025 Vasiliy Glazov <v.glazov@1440.space> - 5.10.7-1
- Update to 5.10.7.

* Mon Jan 27 2025 Vasiliy Glazov <v.glazov@1440.space> - 5.10.6-1
- Update to 5.10.6.

* Fri Jan 10 2025 Vasiliy Glazov <v.glazov@1440.space> - 5.10.3-1
- Update to 5.10.3.

* Thu Jan 09 2025 Vasiliy Glazov <v.glazov@1440.space> - 5.10.2-1
- Update to 5.10.2.

* Wed Dec 18 2024 Vasiliy Glazov <v.glazov@1440.space> - 5.9.0-3
- Remove strict Qt6 requirement.

* Mon Dec 16 2024 Vasiliy Glazov <v.glazov@1440.space> - 5.9.0-2
- Rebuild for new Qt6.

* Fri Dec 06 2024 Vasiliy Glazov <v.glazov@1440.space> - 5.9.0-1
- Update to 5.9.0.

* Mon Nov 25 2024 Vasiliy Glazov <v.glazov@1440.space> - 5.8.3-1
- Update to 5.8.3

* Wed Nov 20 2024 Vasiliy Glazov <v.glazov@1440.space> - 5.8.2-1
- Update 5.8.2.

* Tue Nov 19 2024 Vasiliy Glazov <v.glazov@1440.space> - 5.8.1-2
- Try to disable LTO for aarch64.

* Mon Nov 18 2024 Vasiliy Glazov <v.glazov@1440.space> - 5.8.1-1
- Update to 5.8.1.

* Sun Nov 17 2024 Vasiliy Glazov <v.glazov@1440.space> - 5.8.0-1
- Update to 5.8.0.

* Wed Nov 06 2024 Vasiliy Glazov <v.glazov@1440.space> - 5.7.2-1
- Update to 5.7.2.

* Tue Nov 05 2024 Vasiliy Glazov <v.glazov@1440.space> - 5.7.1-1
- Update to 5.7.1.

* Mon Nov 04 2024 Vasiliy Glazov <v.glazov@1440.space> - 5.6.3-1
- Revert to 5.6.3.

* Sat Nov 02 2024 Vasiliy Glazov <v.glazov@1440.space> - 5.7.1-1
- Update to 5.7.1.

* Fri Nov 01 2024 Vasiliy Glazov <v.glazov@1440.space> - 5.7.0-1
- Update to 5.7.0.

* Thu Oct 17 2024 Vasiliy Glazov <v.glazov@1440.space> - 5.6.3-1
- Update to 5.6.3.

* Tue Oct 15 2024 Vasiliy Glazov <v.glazov@1440.space> - 5.6.2-1
- Update to 5.6.2.

* Tue Oct 08 2024 Vasiliy Glazov <v.glazov@1440.space> - 5.6.1-1
- Update to 5.6.1.

* Mon Oct 07 2024 Vasiliy Glazov <v.glazov@1440.space> - 5.6.0-1
- Update to 5.6.0.

* Sat Aug 03 2024 Vasiliy Glazov <v.glazov@1440.space> - 5.3.2-2
- RPMAUTOSPEC: unresolvable merge

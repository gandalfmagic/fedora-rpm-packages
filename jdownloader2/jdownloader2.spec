Name:           jdownloader2
Version:        2.0
Release:        1%{?dist}
Summary:        Download manager for one-click hosting sites

License:        GPL-3.0-or-later
URL:            https://jdownloader.org/

BuildArch:      noarch

BuildRequires:  systemd-rpm-macros

Source0:        JDownloader
Source1:        JDownloaderHeadless
Source2:        JDownloaderHeadlessCtl
Source3:        functions.sh
Source4:        JDownloaderHeadlessCleanLogin
Source5:        jdownloader.xml
Source6:        jdownloader.desktop
Source7:        jd-containers.desktop
Source8:        jd-container16.png
Source9:        jd-container22.png
Source10:       jd-container24.png
Source11:       jd-container32.png
Source12:       jd-container48.png
Source13:       jd-container256.png
Source14:       jdownloader16.png
Source15:       jdownloader22.png
Source16:       jdownloader24.png
Source17:       jdownloader32.png
Source18:       jdownloader48.png
Source19:       jdownloader256.png
Source20:       jdownloader.service
Source21:       jdownloader2.sysusers

Requires:       coreutils
Requires:       curl
Requires:       dejavu-sans-fonts
Requires:       hicolor-icon-theme
Requires:       java >= 1:17
Requires:       libarchive
Requires:       libXi
Requires:       libXtst
Requires:       procps-ng
Requires:       psmisc
Requires:       util-linux
Requires(pre):  systemd

%description
JDownloader 2 is a download manager for one-click hosting sites.
The package installs launcher scripts and desktop integration; JDownloader
downloads and updates its application files at runtime in /opt/JDownloader.


%prep


%build


%install
install -d -m 0755 %{buildroot}/opt/JDownloaderScripts
install -d -m 2775 %{buildroot}/opt/JDownloader

install -D -m 0755 %{SOURCE0} %{buildroot}/opt/JDownloaderScripts/JDownloader
install -D -m 0755 %{SOURCE1} %{buildroot}/opt/JDownloaderScripts/JDownloaderHeadless
install -D -m 0755 %{SOURCE2} %{buildroot}/opt/JDownloaderScripts/JDownloaderHeadlessCtl
install -D -m 0755 %{SOURCE3} %{buildroot}/opt/JDownloaderScripts/functions.sh
install -D -m 0755 %{SOURCE4} %{buildroot}/opt/JDownloaderScripts/JDownloaderHeadlessCleanLogin

install -D -m 0644 %{SOURCE5} %{buildroot}%{_datadir}/mime/packages/jdownloader.xml
install -D -m 0644 %{SOURCE6} %{buildroot}%{_datadir}/applications/jdownloader.desktop
install -D -m 0644 %{SOURCE7} %{buildroot}%{_datadir}/applications/jd-containers.desktop

install -D -m 0644 %{SOURCE8} %{buildroot}%{_datadir}/icons/hicolor/16x16/mimetypes/jd-container.png
install -D -m 0644 %{SOURCE9} %{buildroot}%{_datadir}/icons/hicolor/22x22/mimetypes/jd-container.png
install -D -m 0644 %{SOURCE10} %{buildroot}%{_datadir}/icons/hicolor/24x24/mimetypes/jd-container.png
install -D -m 0644 %{SOURCE11} %{buildroot}%{_datadir}/icons/hicolor/32x32/mimetypes/jd-container.png
install -D -m 0644 %{SOURCE12} %{buildroot}%{_datadir}/icons/hicolor/48x48/mimetypes/jd-container.png
install -D -m 0644 %{SOURCE13} %{buildroot}%{_datadir}/icons/hicolor/256x256/mimetypes/jd-container.png

install -D -m 0644 %{SOURCE14} %{buildroot}%{_datadir}/icons/hicolor/16x16/apps/jdownloader.png
install -D -m 0644 %{SOURCE15} %{buildroot}%{_datadir}/icons/hicolor/22x22/apps/jdownloader.png
install -D -m 0644 %{SOURCE16} %{buildroot}%{_datadir}/icons/hicolor/24x24/apps/jdownloader.png
install -D -m 0644 %{SOURCE17} %{buildroot}%{_datadir}/icons/hicolor/32x32/apps/jdownloader.png
install -D -m 0644 %{SOURCE18} %{buildroot}%{_datadir}/icons/hicolor/48x48/apps/jdownloader.png
install -D -m 0644 %{SOURCE19} %{buildroot}%{_datadir}/icons/hicolor/256x256/apps/jdownloader.png

install -D -m 0644 %{SOURCE20} %{buildroot}%{_unitdir}/jdownloader.service
install -D -m 0644 %{SOURCE21} %{buildroot}%{_sysusersdir}/jdownloader.conf

mkdir -p %{buildroot}%{_bindir}
ln -s ../../opt/JDownloaderScripts/JDownloader %{buildroot}%{_bindir}/JDownloader
ln -s ../../opt/JDownloaderScripts/JDownloader %{buildroot}%{_bindir}/jdownloader
ln -s ../../opt/JDownloaderScripts/JDownloaderHeadless %{buildroot}%{_bindir}/JDownloaderHeadless
ln -s ../../opt/JDownloaderScripts/JDownloaderHeadlessCtl %{buildroot}%{_bindir}/JDownloaderHeadlessCtl
ln -s ../../opt/JDownloaderScripts/JDownloaderHeadlessCleanLogin %{buildroot}%{_bindir}/JDownloaderHeadlessCleanLogin


%post
%systemd_post jdownloader.service
/usr/bin/update-desktop-database %{_datadir}/applications &>/dev/null || :
/usr/bin/touch --no-create %{_datadir}/icons/hicolor &>/dev/null || :
update-mime-database %{_datadir}/mime &>/dev/null || :

%preun
%systemd_preun jdownloader.service

%postun
%systemd_postun_with_restart jdownloader.service
/usr/bin/update-desktop-database %{_datadir}/applications &>/dev/null || :
/usr/bin/touch --no-create %{_datadir}/icons/hicolor &>/dev/null || :
if [ $1 -eq 0 ]; then
    gtk-update-icon-cache %{_datadir}/icons/hicolor &>/dev/null || :
    update-mime-database %{_datadir}/mime &>/dev/null || :
fi

%posttrans
gtk-update-icon-cache %{_datadir}/icons/hicolor &>/dev/null || :

%files
%dir %attr(2775,jdownloader,jdownloader) /opt/JDownloader
/opt/JDownloaderScripts/
%{_bindir}/JDownloader
%{_bindir}/jdownloader
%{_bindir}/JDownloaderHeadless
%{_bindir}/JDownloaderHeadlessCtl
%{_bindir}/JDownloaderHeadlessCleanLogin
%{_datadir}/mime/packages/jdownloader.xml
%{_datadir}/applications/jdownloader.desktop
%{_datadir}/applications/jd-containers.desktop
%{_datadir}/icons/hicolor/*/mimetypes/jd-container.png
%{_datadir}/icons/hicolor/*/apps/jdownloader.png
%{_unitdir}/jdownloader.service
%{_sysusersdir}/jdownloader.conf


%changelog
* Tue Dec 08 2026 Yuri Bugelli <yuri@yuribugelli.it> - latest-23
- Convert the jdownloader2 AUR package for Fedora RPM packaging

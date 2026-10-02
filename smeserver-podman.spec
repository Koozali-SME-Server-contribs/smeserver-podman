%define name smeserver-podman
%define version 1.0
%define release 8
Summary: Contrib to manage basic podman setup
Name: %{name}
Version: %{version}
Release: %{release}
License: GNU GPL version 2
URL: https://podman.io/
Group: SMEserver/addon
Source: %{name}-%{version}.tar.xz
BuildRoot: %{_tmppath}/%{name}-buildroot
Prefix: %{_prefix}
BuildArchitectures: noarch
BuildRequires: smeserver-devtools
Requires: smeserver-release >= 11.0
Requires: podman
Conflicts: docker-ce
AutoReqProv: no

%description
Koozali SME package to configure podman

%changelog
* Fri Oct 02 2026 John Crisp <jcrisp@safeandsoundit.co.uk> 1.0-8.sme
- Fix missing podman-restart.service.d directory

* Sun Apr 12 2026 John Crisp <jcrisp@safeandsoundit.co.uk> 1.0-7.sme
- Fix borked docker-compose.yml
- Remove unnecesary podman-service db entry

* Wed Mar 04 2026 John Crisp <jcrisp@safeandsoundit.co.uk> 1.0-6.sme
- Fix the post install scripts [SME: 13455]

* Fri Feb 20 2026 John Crisp <jcrisp@safeandsoundit.co.uk> 1.0-5.sme
- Trying to fix configuration file and storage path
- Move config file to /usr/share/container/storage.conf

* Fri Feb 20 2026 John Crisp <jcrisp@safeandsoundit.co.uk> 1.0-4.sme
- Add createlinks for /usr/container/storage.conf
- Add config DB entries for podman and podman-restart

* Thu Feb 19 2026 John Crisp <jcrisp@safeandsoundit.co.uk> 1.0-3.sme
- Add podman-restart service

* Wed Feb 18 2026 John Crisp <jcrisp@safeandsoundit.co.uk>  1.0-2.sme
- Tidy up spec file

* Wed Feb 18 2026 John Crisp <jcrisp@safeandsoundit.co.uk>  1.0-1.sme
- Initial code - create RPM



%prep

%setup -q

%build
perl createlinks

%install
rm -rf $RPM_BUILD_ROOT
(cd root   ; find . -depth -print | cpio -dump $RPM_BUILD_ROOT)
rm -f %{name}-%{version}-filelist
/sbin/e-smith/genfilelist $RPM_BUILD_ROOT \
> %{name}-%{version}-filelist
#echo "%doc COPYING"  >> %{name}-%{version}-filelist
#--dir <dir> 'attr(755,user,grp)' \
#--file <file> 'attr(755,root,root)' \

%clean
cd ..
rm -rf %{name}-%{version}


%pre

%preun

%post

# Add config directories if they don't exist
if [[ ! -d /home/e-smith/files/podman/configs ]]; then
    mkdir -p /home/e-smith/files/podman/configs;
fi

if [[ ! -d /usr/lib/systemd/system/podman.service.d ]]; then
    mkdir -p /usr/lib/systemd/system/podman.service.d;
fi

if [[ ! -d /usr/lib/systemd/system/podman-restart.service.d ]]; then
    mkdir -p /usr/lib/systemd/system/podman-restart.service.d;
fi

if [[ -f /etc/containers/storage.conf ]]; then
    /usr/bin/systemctl stop podman;
    /usr/bin/systemctl stop podman-service;
    mv /etc/containers/storage.conf /etc/containers/storage.old;
fi

echo ""
echo "###################################################"
echo " *"
echo " See https://wiki.contribs.org/Podman"
echo " *"
echo "###################################################"
echo ""
echo "###################################################"
echo " *"
echo " Please run signal-event smeserver-podman-update and then"
echo " Run signal-post-upgrade;signal-event reboot"
echo " *"
echo "###################################################"
echo ""



%postun
%files -f %{name}-%{version}-filelist
%defattr(-,root,root)

# And this?
# rm -rf /usr/lib/systemd/system/podman.service.d

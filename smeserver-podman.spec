%define name smeserver-podman
%define version 1.0
%define release 2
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
* Wed Feb 18 2026 John Crisp <jcrisp@safeandsoundit.co.uk>  1.0-2.sme
- Tidy up spec file

* Wed Feb 18 2026 John Crisp <jcrisp@safeandsoundit.co.uk>  1.0-1.sme
- Initial code - create RPM



%prep

%setup -q

%build
perl createlinks

%install
rm -rf $$RPM_BUILD_ROOT
(cd root   ; find . -depth -print | cpio -dump $$RPM_BUILD_ROOT)
rm -f %{name}-%{version}-filelist
/sbin/e-smith/genfilelist $$RPM_BUILD_ROOT \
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

%postun
%files -f %{name}-%{version}-filelist
%defattr(-,root,root)


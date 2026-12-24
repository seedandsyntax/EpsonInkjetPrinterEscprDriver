%global optflags %{optflags} -Wno-implicit-function-declaration

Name:           epson-inkjet-printer-escpr
Summary:        Drivers for Epson inkjet printers
Epoch:          1
Version:        1.8.10
Release:        1%{?dist}
License:        GPL-2.0-or-later
URL:            https://support.epson.net/linux/Printer/LSB_distribution_pages/en/escpr.php
# Official Epson 1.8.10 source RPM from Download Center
Source0:        https://download-center.epson.com/f/module/d3003be6-1230-4495-a683-b627604d565c/epson-inkjet-printer-escpr-1.8.10-1.src.rpm
Source1: %{name}.rpmlintrc

Patch1: fix-obsolete-libtool-macro.patch

BuildRequires:  gcc
BuildRequires:  automake
BuildRequires:  autoconf
BuildRequires:  chrpath
BuildRequires:  libtool
BuildRequires:  cups-devel
BuildRequires:  libjpeg-devel
BuildRequires:  make

# All current Fedoras and modern RHEL
%if 0%{?fedora} || 0%{?rhel} >= 8
# For automatic detection of printer drivers
BuildRequires:  python3-cups
%else
# For automatic detection of printer drivers
BuildRequires:  python-cups
%endif
# For dir ownership
Requires:       cups-filesystem

%description
This package contains drivers for Epson Inkjet printers that use
the New Generation Epson Printer Control Language.

Upstream information:
https://support.epson.net/linux/Printer/LSB_distribution_pages/en/escpr.php

Supported models (from included PPD files):
Epson Artisan: 630/700/710/720/730/800/810/830/837/1430
E: 150/200/300/330/330S/340/350/360/370/500/520/530/600/700/720/800/810/820/
830/840/850; EC-C110
EP: 10VA/30VA/306/315/702A/703A/704A/705A-717A/719A/774A-777A/
801A-804A/805A-819A/901A/901F/902A/903A/903F/904A/904F/905A-907F/
976A3-979A3/4004/M476T/M552T/M553T/M570T
ET: 1110/1810/2400/2500/2550/2600/2610/2650/2700/2710/2720/2750/2760/
2800/2810/2820/2850/2860/2870/4500/4550/4700/4800/7700/7750/16500
ET-M: 1100/1120/2120
EW: 052A/056A/456A/M571T/M5071FT/M660FT/M770T/M970A3T; K200/K300
L: 364-396/405-495/565-655/805-850/1110/1270/1455/3050-3110/3150/3160/
3250-3280/4150/4160/4260/4350/5190/5290/5310/7160/7180
M: 200/205/1100/1120/2110/2120
ME: 200/301/303/400; ME Office 510/520/530/560W/570/600F/620F/650FN/
700FW/900WD/940FW/960FWD
NX/TX: NX230/TX230, NX430/TX435; PF: 70/71/81
PictureMate: 500/Deluxe/Express/PM-200-310
PM: 400/A750/A820/A840/A840S/A890/A920/A940/A950/A970/D600/D800/D870/
G850/G4500/T960/T990
PX: 5V/7V/046A-049A/205/404A-437A/501A-505F/535F/601F-603F/605F/
673F/675F/1600F/1700F/5600/A620/A640/A650/A720/A740/B700/B750F/FA700/
G5300/M160T/S160T/M350F/S350/M650A/M650F/M740F/M741F/M840F/M840FX/
M860F/M5040F/M5041F/M7050/M7050FP/M7050FX/S05/S06/S155/S170T/
S170UT/S505/S740/S840/S840X/S860/S5040/S7050/S7050PS/S7050X
ST: 2000/ST-C2100
Stylus CX: 2800-9400Fax
Stylus DX: 3800-9400F
Stylus NX: 200-635
Stylus Office BX: 300F-935
Stylus Office TX: 300F-620FWD
Stylus Photo: 1400-1500, PX650-830, R240-390/R1900/R2000/R2880/R3000/
RX520-690/TX650-810FW
Stylus SX: 200-620FW
Stylus TX: 200-560WD
TX: TX220/NX220, TX320/WorkForce320, TX420/NX420, TX720/Artisan720,
TX820/Artisan830
WF: 100/110/2510-2540/2630-2660/2750-2760/2810/2830/2850/2930-2950/
2970/3010/3520-3540/3620/3640/4630/4640/5110/5190/5620/5690/6090/6530/
6590/7110/7510-7525/7610/7620/8010/8090/8510/8590
WF-M: 1130/1560/5190/5690/R4640/R5190/R5690/R8590/2110/2870/2840/
2820/2910
WP: 4010-4595/M4011-M4595
WorkForce: 310/320/435/500/520/545/600/610/620/630/645/840/845
XP: 55/65/200-960/2100/2200/3100/4100/4200/4250/7100

%prep
rpm2cpio %{SOURCE0} | cpio -idmv
tar xf %{name}-%{version}-1.tar.gz
%setup -q -T -D
%patch -P1 -p1

%build
autoreconf -i
%configure --disable-static --enable-shared --disable-rpath
%make_build

%install
make install DESTDIR=%{buildroot} CUPS_PPD_DIR=%{_datadir}/ppd/Epson
# Get rid of .la files
rm -f %{buildroot}%{_libdir}/*.la
# Compress ppd files
for ppd in %{buildroot}%{_datadir}/ppd/Epson/epson-inkjet-printer-escpr/*.ppd; do
 gzip $ppd
done
# Get rid of rpath
chrpath --delete %{buildroot}%{_cups_serverbin}/filter/epson-escpr
# Copy documentation
cp -a README README.ja COPYING AUTHORS NEWS ..

# Get rid of .so file, since no headers are installed.
rm %{buildroot}%{_libdir}/libescpr.so

%ldconfig_scriptlets

%check
LD_LIBRARY_PATH=%{buildroot}%{_libdir} %{buildroot}%{_cups_serverbin}/filter/epson-escpr --version 2>&1 | grep -q "%{version}"
LD_LIBRARY_PATH=%{buildroot}%{_libdir} %{buildroot}%{_cups_serverbin}/filter/epson-escpr-wrapper --version 2>&1 | grep -q "%{version}"

%files
%license COPYING
%doc README README.ja AUTHORS NEWS
%{_cups_serverbin}/filter/epson-*
%{_datadir}/ppd/Epson/
%{_libdir}/libescpr.so.*

%changelog
* Thu Dec 24 2026 Mirza Ishan Beg <seedandsyntax@gmail.com> - 1:1.8.10-1
- Update to 1.8.10
- Use upstream Epson SRPM from Download Center as Source0
- Build with -Wno-implicit-function-declaration for GCC 15 compatibility
- Add Source1 from rpmlintrc
- Replace obsolete AC_PROG_LIBTOOL with LT_INIT

* Thu Jan 16 2025 Fedora Release Engineering <releng@fedoraproject.org> - 1:1.7.21-9.1lsb3.2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_42_Mass_Rebuild

* Thu Jul 25 2024 Miroslav Suchý <msuchy@redhat.com> - 1:1.7.21-8.1lsb3.2
- convert license to SPDX

* Wed Jul 17 2024 Fedora Release Engineering <releng@fedoraproject.org> - 1:1.7.21-7.1lsb3.2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_41_Mass_Rebuild

* Wed Jan 24 2024 Fedora Release Engineering <releng@fedoraproject.org> - 1:1.7.21-6.1lsb3.2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_40_Mass_Rebuild

* Fri Jan 19 2024 Fedora Release Engineering <releng@fedoraproject.org> - 1:1.7.21-5.1lsb3.2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_40_Mass_Rebuild

* Wed Jul 19 2023 Fedora Release Engineering <releng@fedoraproject.org> - 1:1.7.21-4.1lsb3.2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_39_Mass_Rebuild

* Thu Jan 19 2023 Fedora Release Engineering <releng@fedoraproject.org> - 1:1.7.21-3.1lsb3.2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_38_Mass_Rebuild

* Fri Jan 13 2023 Timm Bäder <tbaeder@redhat.com> - 1:1.7.21-2.1lsb3.2
- Fix an implicit function declaration
- https://fedoraproject.org/wiki/Toolchain/PortingToModernC

* Wed Sep 28 2022 Orion Poplawski <orion@nwra.com>  - 1:1.7.21-1.1lsb3.2
- Update to 1.7.21
- Update conditionals

* Thu Jul 21 2022 Fedora Release Engineering <releng@fedoraproject.org> - 1:1.7.18-2.1lsb3.2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_37_Mass_Rebuild

* Wed May 18 2022 Susi Lehtola <jussilehtola@fedoraproject.org> - 1:1.7.18-1.1lsb3.2
- Update to 1.7.18.

* Thu Jan 20 2022 Fedora Release Engineering <releng@fedoraproject.org> - 1:1.7.10-3.1lsb3.2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_36_Mass_Rebuild

* Wed Jul 21 2021 Fedora Release Engineering <releng@fedoraproject.org> - 1:1.7.10-2.1lsb3.2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_35_Mass_Rebuild

* Thu May 06 2021 Susi Lehtola <jussilehtola@fedoraproject.org> - 1:1.7.10-1.1lsb3.2
- Update to 1.7.10.

* Tue Mar 16 2021 Susi Lehtola <jussilehtola@fedoraproject.org> - 1:1.7.9-1.1lsb3.2
- Update to 1.7.9.

* Tue Jan 26 2021 Fedora Release Engineering <releng@fedoraproject.org> - 1:1.7.7-2.1lsb3.2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_34_Mass_Rebuild

* Mon Jul 27 2020 Susi Lehtola <jussilehtola@fedoraproject.org> - 1:1.7.7-1.1lsb3.2
- Update to 1.7.7.

* Mon Jul 27 2020 Fedora Release Engineering <releng@fedoraproject.org> - 1:1.6.41-4.1lsb3.2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_33_Mass_Rebuild

* Tue Jan 28 2020 Fedora Release Engineering <releng@fedoraproject.org> - 1:1.6.41-3.1lsb3.2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_32_Mass_Rebuild

* Wed Jul 24 2019 Fedora Release Engineering <releng@fedoraproject.org> - 1:1.6.41-2.1lsb3.2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_31_Mass_Rebuild

* Wed Jul 03 2019 Susi Lehtola <jussilehtola@fedoraproject.org> - 1:1.6.41-1.1lsb3.2
- Update to 1.6.41.

* Thu Jan 31 2019 Fedora Release Engineering <releng@fedoraproject.org> - 1:1.6.30-2.1lsb3.2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_30_Mass_Rebuild

* Tue Oct 09 2018 Susi Lehtola <jussilehtola@fedoraproject.org> - 1:1.6.30-1.1lsb3.2
- Update to 1.6.30.

* Thu Jul 12 2018 Fedora Release Engineering <releng@fedoraproject.org> - 1:1.6.20-2.1lsb3.2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_29_Mass_Rebuild

* Sun Apr 15 2018 Susi Lehtola <jussilehtola@fedoraproject.org> - 1:1.6.20-1.1lsb3.2
- Update to 1.6.20.

* Thu Mar 15 2018 Iryna Shcherbina <ishcherb@redhat.com> - 1:1.6.17-4.1lsb3.2
- Update Python 2 dependency declarations to new packaging standards
  (See https://fedoraproject.org/wiki/FinalizingFedoraSwitchtoPython3)

* Wed Feb 28 2018 Susi Lehtola <jussilehtola@fedoraproject.org> - 1:1.6.17-3.1lsb3.2
- Added gcc buildrequires.

* Wed Feb 07 2018 Fedora Release Engineering <releng@fedoraproject.org> - 1:1.6.17-2.1lsb3.2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_28_Mass_Rebuild

* Tue Dec 12 2017 Susi Lehtola <jussilehtola@fedoraproject.org> - 1:1.6.17-1.1lsb3.2
- Update to 1.6.17.

* Wed Aug 02 2017 Fedora Release Engineering <releng@fedoraproject.org> - 1:1.6.13-3.1lsb3.2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_27_Binutils_Mass_Rebuild

* Wed Jul 26 2017 Fedora Release Engineering <releng@fedoraproject.org> - 1:1.6.13-2.1lsb3.2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_27_Mass_Rebuild

* Thu Jun 22 2017 Susi Lehtola <jussilehtola@fedoraproject.org> - 1:1.6.13-1.1lsb3.2
- Update to 1.6.13.

* Fri Feb 10 2017 Fedora Release Engineering <releng@fedoraproject.org> - 1:1.6.10-3.1lsb3.2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_26_Mass_Rebuild

* Wed Nov 30 2016 Susi Lehtola <jussilehtola@fedoraproject.org> - 1:1.6.10-2.1lsb3.2
- Fix FTBFS in rawhide.
- Add patch that fixes crashes (BZ #1400346).

* Thu Nov 24 2016 Susi Lehtola <jussilehtola@fedoraproject.org> - 1:1.6.10-1.1lsb3.2
- Update to 1.6.10.

* Sun Apr 24 2016 Susi Lehtola <jussilehtola@fedoraproject.org> - 1:1.5.2-3.1lsb3.2
- Roll back to 1.5.2 due to serious bug in 1.6.x series.

* Sun Apr 24 2016 Susi Lehtola <jussilehtola@fedoraproject.org> - 1.6.5-1.1lsb3.2
- Update to 1.6.5.

* Thu Mar 31 2016 Susi Lehtola <jussilehtola@fedoraproject.org> - 1.6.4-1.1lsb3.2
- Make sure driver provides are autodetected (BZ #1323033).
- Update to 1.6.4.

* Wed Feb 03 2016 Fedora Release Engineering <releng@fedoraproject.org> - 1.5.2-2.1lsb3.2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_24_Mass_Rebuild

* Mon Sep 21 2015 Susi Lehtola <jussilehtola@fedoraproject.org> - 1.5.2-1.1lsb3.2
- Update to 1.5.2.

* Tue Aug 11 2015 Susi Lehtola <jussilehtola@fedoraproject.org> - 1.5.0-1.1lsb3.2
- Update to 1.5.0.

* Wed Jun 17 2015 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 1.4.3-2.1lsb3.2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_23_Mass_Rebuild

* Thu Oct 30 2014 Orion Poplawski <orion@cora.nwra.com> - 1.4.3-1.1lsb3.2
- Update to 1.4.3

* Sat Aug 16 2014 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 1.3.1-3.1lsb3.2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_21_22_Mass_Rebuild

* Sat Jun 07 2014 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 1.3.1-2.1lsb3.2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_21_Mass_Rebuild

* Tue Jan 07 2014 Susi Lehtola <jussilehtola@fedoraproject.org> - 1.3.1-1.1lsb3.2
- Added BR: python-cups (BZ #1049528).
- Update to 1.3.1.

* Sun Nov 03 2013 Susi Lehtola <jussilehtola@fedoraproject.org> - 1.3.0-1.1lsb3.2
- Update to 1.3.0.

* Sat Aug 03 2013 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 1.2.3-2.1lsb3.2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_20_Mass_Rebuild

* Tue Jul 23 2013 Orion Poplawski <orion@cora.nwra.com> - 1.2.3-1.1lsb3.2
- Update to 1.2.3
- spec cleanup

* Wed Feb 13 2013 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 1.2.2-2.1lsb3.2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_19_Mass_Rebuild

* Wed Jul 18 2012 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 1.1.1-2.1lsb3.2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_18_Mass_Rebuild

* Sat Jun 16 2012 Jussi Lehtola <jussilehtola@fedoraproject.org> - 1.1.1-1.1lsb3.2
- Update to 1.1.1.

* Fri Jan 13 2012 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 1.1.0-2.1lsb3.2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_17_Mass_Rebuild

* Fri Sep 30 2011 Jussi Lehtola <jussilehtola@fedoraproject.org> - 1.1.0-1.1lsb3.2
- Update to 1.1.0.

* Sun Aug 28 2011 Jussi Lehtola <jussilehtola@fedoraproject.org> - 1.0.4-3.1lsb3.2
- No sense in shipping .so file without headers; dropped -devel.

* Wed Jul 13 2011 Jussi Lehtola <jussilehtola@fedoraproject.org> - 1.0.4-2.1lsb3.2
- Get rid of rpath.

* Mon Jul 11 2011 Jussi Lehtola <jussilehtola@fedoraproject.org> - 1.0.4-1.1lsb3.2
- First release.

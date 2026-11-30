# lsb.spec.in -- an rpm spec file templete for LSB package
# Epson Inkjet Printer Driver (ESC/P-R) for Linux
# Copyright (C) Seiko Epson Corporation 2014.
#  This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; either version 2 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program; if not, write to the Free Software
# Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110, USA.
License: GPL-2.0-or-later

%define pkg     epson-inkjet-printer-escpr
%define ver     1.8.10
%define rel     1

# used in RPM macro set for the LSB Driver Development Kit
%define drivername      epson-inkjet-printer-escpr
%define driverstr       epson-inkjet-printer-escpr
%define manufacturer    EPSON
%define supplier        %{drivername}

%define extraversion    -%{rel}
%define supplierstr     Seiko Epson Corporation

AutoReqProv: no

Name: %{pkg}
Version: %{ver}
%global debug_package %{nil}
Release: %{rel}
Source0: %{name}-%{version}-%{release}.tar.gz
Patch0: fix-gcc15-build-failures.patch
%global _cupsserverbin %{_exec_prefix}/lib/cups
%global _cupsppd %{_datadir}/ppd
Vendor: Seiko Epson Corporation
URL: http://download.ebz.epson.net/dsc/search/01/search/?OSC=LX
Group: Applications/System
Summary: Epson Inkjet Printer Driver (ESC/P-R) for Linux

%description
This software is a filter program used with Common UNIX Printing
System (CUPS) from the Linux. This can supply the high quality print
with Seiko Epson Color Ink Jet Printers.

This product supports only EPSON ESC/P-R printers. This package can be
used for all EPSON ESC/P-R printers.

For detail list of supported printer, please refer to below site:
http://download.ebz.epson.net/dsc/search/01/search/?OSC=LX

# Packaging settings
%prep
%setup -q
%patch 0 -p1
autoreconf -fi
sed -i 's/59 Temple Place, Suite 330, Boston, MA  02111-1307  USA/51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA/' COPYING
sed -i 's/\r$//' README.fr

%build
%configure \
        --host=%{_target} \
         \
        --with-cupsfilterdir=%{_cupsserverbin}/filter \
        --with-cupsppddir=%{_cupsppd}
make pkgdatadir=%{_datadir}

%install
rm -rf %{buildroot}
# Make directories
install -d %{buildroot}%{_cupsserverbin}/filter
install -d %{buildroot}%{_libdir}
install -d %{buildroot}%{_datadir}
install -d %{buildroot}%{_docdir}/%{name}
make install-strip DESTDIR=%{buildroot} pkgdatadir=%{_datadir}
install -m 644 README README.ja README.fr AUTHORS NEWS %{buildroot}%{_docdir}/%{name}
rm -f %{buildroot}%{_libdir}/*.a
rm -f %{buildroot}%{_libdir}/*.la
rm -f %{buildroot}%{_libdir}/libescpr.so

%check
# No test suite provided by the upstream

%files
%defattr(-,root,root)
%{_cupsserverbin}/filter/epson-escpr
%{_cupsserverbin}/filter/epson-escpr-wrapper
%{_libdir}/libescpr.so*
%{_cupsppd}/epson-inkjet-printer-escpr/*.ppd
%license COPYING
%doc %{_docdir}/%{name}/*

%changelog
* Fri Nov 13 2026 Mirza Ishan Beg <seedandsyntax@gmail.com> - 1.8.10-1
- Initial package rebuild, fixed GCC 15 compilation errors.

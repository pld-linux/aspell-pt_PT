Summary:	Portuguese dictionaries for aspell
Summary(pl.UTF-8):	Portugalskie słowniki dla aspella
Name:		aspell-pt_PT
Version:	20251001
Release:	1
License:	GPL
Group:		Applications/Text
Source0:	https://natura.di.uminho.pt/download/sources/Dictionaries/aspell6/aspell6.pt-%{version}.tar.bz2
# Source0-md5:	be5c53445372736464ebeb8ec44d40b1
URL:		https://natura.di.uminho.pt/
# first release with dictionary hashes independent of size_t
BuildRequires:	aspell >= 3:0.60.8.3-2
BuildRequires:	which
Requires:	aspell >= 3:0.60.8.3-2
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Portuguese dictionaries (i.e. word lists) for aspell.

%description -l pl.UTF-8
Portugalskie słowniki (listy słów) dla aspella.

%prep
%setup -q -n aspell6-pt_PT-%{version}-0

%build
# note: configure is not autoconf-generated
./configure

%{__make}

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc Copyright README doc/LEIAME.txt
%{_prefix}/lib/aspell/pt_PT.multi
%{_prefix}/lib/aspell/pt_PT.rws
%{_datadir}/aspell/pt_PT.dat
%{_datadir}/aspell/pt_PT_affix.dat
%{_datadir}/aspell/pt_PT_repl.dat

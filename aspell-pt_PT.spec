Summary:	Portuguese dictionaries for aspell
Summary(pl.UTF-8):	Portugalskie słowniki dla aspella
Name:		aspell-pt_PT
Version:	20190329
%define	subv	1-0
Release:	4
License:	GPL
Group:		Applications/Text
Source0:	https://ftp.gnu.org/gnu/aspell/dict/pt_PT/aspell6-pt_PT-%{version}-%{subv}.tar.bz2
# Source0-md5:	195acd01a505876f46f3a13d2c11ea1f
URL:		http://aspell.net/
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
%setup -q -n aspell6-pt_PT-%{version}-%{subv}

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
%doc Copyright README
%{_prefix}/lib/aspell/pt_PT.multi
%{_prefix}/lib/aspell/pt_PT.rws
%{_prefix}/lib/aspell/portugues.alias
%{_prefix}/lib/aspell/portuguese.alias
%{_datadir}/aspell/pt_PT.dat
%{_datadir}/aspell/pt_PT_affix.dat
%{_datadir}/aspell/pt_PT_repl.dat

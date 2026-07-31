Summary:	Music editor, Impulse Tracker clone
Name:	schismtracker
Version:	20260524
Release:	1
License:	GPLv2+
Group:	Sound
Url:	https://schismtracker.org
Source0:	https://github.com/schismtracker/schismtracker/releases/download/%{version}/%{name}-%{version}.source.tar.gz
# dropped (no longer applies): Patch0:	schismtracker-20260524-drop-unknown-Werror-flags.patch
BuildRequires:		autoconf
BuildRequires:		automake
BuildRequires:		desktop-file-utils
BuildRequires:		libtool-base
BuildRequires:		make
BuildRequires:		perl-open
BuildRequires:		slibtool
BuildRequires:		pkgconfig(alsa)
BuildRequires:		pkgconfig(jack)
BuildRequires:		pkgconfig(flac)
BuildRequires:		pkgconfig(libavcodec)
BuildRequires:		pkgconfig(libavformat)
BuildRequires:		pkgconfig(libavutil)
BuildRequires:		pkgconfig(libutf8proc)
BuildRequires:		pkgconfig(sdl)
BuildRequires:		pkgconfig(sdl2)
BuildRequires:		pkgconfig(sdl3)
BuildRequires:		pkgconfig(x11)
BuildRequires:		pkgconfig(xext)
BuildRequires:		pkgconfig(xfixes)
BuildRequires:		pkgconfig(xv)

%description
Schism Tracker is a free reimplementation of Impulse Tracker, a program used
to create high quality music without the requirements of specialized,
expensive equipment, and with a unique "finger feel" that is difficult to
replicate in-part. The player is based on a highly modified version of the
Modplug engine, with a number of bug-fixes and changes to improve IT playback.

%files
%doc AUTHORS COPYING NEWS README.md
%{_bindir}/%{name}
%{_datadir}/applications/%{name}.desktop
%{_datadir}/icons/hicolor/*x*/apps/%{name}.png
%{_datadir}/icons/hicolor/scalable/apps/%{name}.svg
%{_datadir}/pixmaps/%{name}.png
%{_mandir}/man1/%{name}.1*

#-----------------------------------------------------------------------------

%prep
%autosetup -p1 -n %{name}-%{version}


%build
autoreconf -vfi
# With sdl3 build fails
%configure --without-sdl3 \
					--with-sdl12 \
					--with-sdl2 \
					--with-x

%make_build


%install
%make_install

# Rename provided icon...
mv %{buildroot}%{_datadir}/pixmaps/schism-icon-128.png %{buildroot}%{_datadir}/pixmaps/%{name}.png
# ... and install more sizes
for size in 16 22 24 32 36 48 64 72 96 128 192; do
    install -D -m 0644 icons/schism-icon-$size.png %{buildroot}%{_datadir}/icons/hicolor/${size}x${size}/apps/%{name}.png
done
install -D -m 0644 icons/schism-icon.svg %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/%{name}.svg

# Fix provided .desktop file
mv %{buildroot}%{_datadir}/applications/schism.desktop %{buildroot}%{_datadir}/applications/%{name}.desktop
desktop-file-edit --set-icon="%{name}" \
								--remove-key=Version \
								%{buildroot}%{_datadir}/applications/%{name}.desktop

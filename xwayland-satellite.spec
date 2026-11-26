%define debug_package %nil

Name:		xwayland-satellite
Version:	0.8.2
Release:	1
Summary:	Rootless Xwayland integration for any Wayland compositor
Group:		Graphical desktop/Other
License:	MPL-2.0
URL:		https://github.com/Supreeeme/xwayland-satellite
Source0:	%{url}/archive/v%{version}/%{name}-%{version}.tar.gz
Source1:	%{name}-%{version}-vendor.tar.xz
Source2:	%{name}.service

BuildRequires:	rust-packaging
BuildRequires:	systemd-rpm-macros
BuildRequires:	clang
BuildRequires:	pkgconfig(xcb)
BuildRequires:	pkgconfig(xcb-cursor)
BuildRequires:	pkgconfig(systemd)

Requires:	xwayland >= 23.1

%description
xwayland-satellite grants rootless Xwayland integration to any Wayland
compositor implementing xdg_wm_base and viewporter. This is particularly
useful for compositors such as niri that do not implement rootless
Xwayland support themselves.

%prep
%autosetup -a1
%cargo_prep -v vendor

%build
# No .git in the source tarball, so make vergen emit its idempotent
# sentinel instead of trying (and failing) to run git. The code
# explicitly handles VERGEN_IDEMPOTENT_OUTPUT in src/lib.rs.
export VERGEN_IDEMPOTENT=true
cargo build --offline --release --features systemd

%install
install -m 0755 -Dp target/release/%{name} %{buildroot}%{_bindir}/%{name}
install -Dm 0644 %{S:2} %{buildroot}%{_userunitdir}/%{name}.service

%files
%license LICENSE
%doc README.md ARCHITECTURE.md
%{_bindir}/%{name}
%{_userunitdir}/%{name}.service

%global tl_name lucide-icons
%global tl_revision 79596

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.23.0
Release:	%{tl_revision}.1
Summary:	Use lucide-icons through LaTeX commands
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/lucide-icons
License:	lppl1.3c isc
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/lucide-icons.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/lucide-icons.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides commands like twemojis which allow to use Lucide-
Icons through LaTeX commands. The implementation relies on images (PDF
from SVG) and should work on every installation.


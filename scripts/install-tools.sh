#!/usr/bin/env bash
# Installs pandoc, Tectonic, epubcheck and the fonts for Chinese and Nôm on an x86_64 Linux host, at the versions and checksums of the file EDITION.
# Usage: scripts/install-tools.sh pandoc tectonic epubcheck noto_serif_tc nom_na_tong
# The variable PREFIX gives a different folder, for example PREFIX=$HOME/classics-tools. The default is /usr/local.
set -euo pipefail
cd "$(dirname "$0")/.."

prefix="${PREFIX:-/usr/local}"
mkdir -p "$prefix" 2>/dev/null || true
if [ -w "$prefix" ] && { [ ! -e "$prefix/bin" ] || [ -w "$prefix/bin" ]; }; then as=(env); else as=(sudo); fi

pin() { sed -n "s/^$1:[[:space:]]*\"\{0,1\}\([^\"]*\)\"\{0,1\}$/\1/p" EDITION; }

fetch() { # url, checksum, file
  curl -fsSL --retry 3 -o "$3" "$1"
  echo "$2  $3" | sha256sum --check --quiet
}

work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT

for name in "$@"; do
  version="$(pin "$name")"
  sum="$(pin "${name}_sha256")"
  case "$name" in
    pandoc)
      fetch "https://github.com/jgm/pandoc/releases/download/${version}/pandoc-${version}-linux-amd64.tar.gz" "$sum" "$work/pandoc.tar.gz"
      "${as[@]}" tar -xzf "$work/pandoc.tar.gz" -C "$prefix" --strip-components 1
      ;;
    tectonic)
      fetch "https://github.com/tectonic-typesetting/tectonic/releases/download/tectonic%40${version}/tectonic-${version}-x86_64-unknown-linux-musl.tar.gz" "$sum" "$work/tectonic.tar.gz"
      "${as[@]}" mkdir -p "$prefix/bin"
      "${as[@]}" tar -xzf "$work/tectonic.tar.gz" -C "$prefix/bin"
      ;;
    epubcheck)
      fetch "https://github.com/w3c/epubcheck/releases/download/v${version}/epubcheck-${version}.zip" "$sum" "$work/epubcheck.zip"
      "${as[@]}" mkdir -p "$prefix/lib"
      "${as[@]}" unzip -q -o "$work/epubcheck.zip" -d "$prefix/lib"
      "${as[@]}" ln -sfn "epubcheck-${version}" "$prefix/lib/epubcheck"
      ;;
    noto_serif_tc)
      file=NotoSerifCJKtc-Regular.otf
      fetch "https://raw.githubusercontent.com/notofonts/noto-cjk/Serif${version}/Serif/OTF/TraditionalChinese/${file}" "$sum" "$work/$file"
      "${as[@]}" install -D -m 644 "$work/$file" "$prefix/share/classics-fonts/$file"
      ;;
    nom_na_tong)
      file=NomNaTong-Regular.otf
      fetch "https://github.com/nomfoundation/font/releases/download/v${version}/${file}" "$sum" "$work/$file"
      "${as[@]}" install -D -m 644 "$work/$file" "$prefix/share/classics-fonts/$file"
      ;;
    *)
      echo "install-tools: unknown tool: $name" >&2
      exit 2
      ;;
  esac
  echo "$name $version"
done

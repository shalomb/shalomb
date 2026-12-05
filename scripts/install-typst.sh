#!/bin/sh
# Install a pinned Typst static binary under ~/.local/bin when the machine has none.
# Works identically locally, in GitHub Actions, and on Cloudflare Pages.
# The download is verified against a pinned SHA-256.
set -eu

version=v0.15.1
sha256_x86_64=a6d077d0a95eed5a2eba715b2dae06be954f624ccbf85758a03f389ded33118c
sha256_aarch64=5aa8d74a3d906e60ea12a66ac2f37f8eef1b14cbad7182a745e393a10c23dcee

dest=${1:-$HOME/.local/bin}

case "$(uname -m)" in
	x86_64) arch=x86_64; sum=$sha256_x86_64 ;;
	aarch64 | arm64) arch=aarch64; sum=$sha256_aarch64 ;;
	*) echo "install-typst: no typst build for $(uname -m)" >&2; exit 1 ;;
esac

dir="typst-${arch}-unknown-linux-musl"
file="${dir}.tar.xz"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

echo "installing typst ${version} (${arch}) into ${dest}"
curl -fsSL -o "$tmp/$file" "https://github.com/typst/typst/releases/download/${version}/${file}"
(cd "$tmp" && echo "$sum  $file" | sha256sum -c -)
mkdir -p "$dest"
tar -xJf "$tmp/$file" -C "$tmp" "${dir}/typst"
install -m 0755 "$tmp/${dir}/typst" "${dest}/typst"
"${dest}/typst" --version

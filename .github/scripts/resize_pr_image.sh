#!/usr/bin/env bash
# Resize an image in a curated submission in place.
#
# Usage: resize_pr_image.sh folder [image] [ratio]
#   folder  Folder name under data/curated.
#   image   Plain PNG filename inside the folder. Defaults to every PNG there.
#   ratio   Scale factor, e.g. 0.5. Defaults to fitting the check limits.
#
# Requires: bash, perl, awk, Python (Pillow is installed on demand).

set -euo pipefail
export LC_ALL=C.UTF-8

script_dir=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
# shellcheck source=lib.sh
source "${script_dir}/lib.sh"
cd "${script_dir}/../.."

die() {
  echo "Error: $*" >&2
  exit 1
}

folder=${1:-}
image=${2:-}
ratio=${3:-}

is_safe_name "${folder}" || die "Invalid folder name: ${folder}"
dir=data/curated/${folder}
[[ -d ${dir} ]] || die "Folder ${dir} does not exist."

if [[ -n ${ratio} ]]; then
  [[ ${ratio} =~ ^([0-9]+\.?[0-9]*|\.[0-9]+)$ ]] &&
    awk -v r="${ratio}" 'BEGIN { exit !(r > 0 && r <= 1) }' ||
    die "Ratio must be a number greater than 0 and at most 1: ${ratio}"
  pct=$(awk -v r="${ratio}" 'BEGIN { printf "%.4f", r * 100 }')
fi

images=()
if [[ -n ${image} ]]; then
  is_safe_name "${image}" || die "Image must be a plain filename: ${image}"
  [[ -f ${dir}/${image} ]] || die "Image ${dir}/${image} does not exist."
  images=("${image}")
else
  for f in "${dir}"/*.png; do
    [[ -f ${f} ]] && images+=("${f##*/}")
  done
  [[ ${#images[@]} -gt 0 ]] || die "No images found in ${dir}."
fi

for img in "${images[@]}"; do
  echo "Resizing ${dir}/${img}"
  fit_image "${dir}/${img}" "${dir}/${img}" "${pct:-}"
done

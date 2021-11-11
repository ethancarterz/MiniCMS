#!/usr/bin/env bash

set -euo pipefail

CONFIG_PATH="${1:-examples/site.json}"

python -m minicms.cli --config "${CONFIG_PATH}"


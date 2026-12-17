#!/usr/bin/env bash
# Publish the built site to the web host (kept after the 2.0 rollback).
set -euo pipefail

SITE_DIR="${SITE_DIR:-build/site}"
HOST="${DEPLOY_HOST:-web1.example.net}"
DEST="/var/www/tally"

echo "deploying ${SITE_DIR} to ${HOST}:${DEST}"
rsync -az --delete "${SITE_DIR}/" "${HOST}:${DEST}/"
echo "done"

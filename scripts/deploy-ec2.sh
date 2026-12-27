
#!/usr/bin/env bash
set -Eeuo pipefail

APP_DIR="/home/ubuntu/aws-log-archiver"
RELEASE_ID="${RELEASE_ID:?RELEASE_ID is required}"
ARCHIVE_PATH="${ARCHIVE_PATH:?ARCHIVE_PATH is required}"

if [[ ! "$RELEASE_ID" =~ ^[0-9a-f]{40}$ ]]; then
    echo "ERROR: Invalid Git commit SHA."
    exit 1
fi

RELEASES_DIR="$APP_DIR/releases"
RELEASE_DIR="$RELEASES_DIR/$RELEASE_ID"
STAGING_DIR="$RELEASES_DIR/.staging-$RELEASE_ID"
CURRENT_LINK="$APP_DIR/current"

echo "Starting deployment: $RELEASE_ID"

# Verify the existing application configuration.
if [[ ! -f "$APP_DIR/config/config.yaml" ]]; then
    echo "ERROR: Existing application configuration not found."
    exit 1
fi

# Make repeated successful deployments idempotent.
if [[ "$(readlink -f "$CURRENT_LINK" 2>/dev/null || true)" == "$RELEASE_DIR" ]]; then
    echo "This release is already active."
    exit 0
fi

if [[ -e "$RELEASE_DIR" ]]; then
    echo "ERROR: Release already exists but is not active."
    exit 1
fi

# Prepare a clean staging directory.
rm -rf -- "$STAGING_DIR"
install -d -o ubuntu -g ubuntu "$STAGING_DIR"

# Extract the tested application package.
sudo -u ubuntu -- tar -xzf "$ARCHIVE_PATH" -C "$STAGING_DIR"

# Connect the release to the existing local configuration.
ln -s "$APP_DIR/config" "$STAGING_DIR/config"

# Create an isolated Python environment.
sudo -u ubuntu -- python3 -m venv "$STAGING_DIR/.venv"

# Install production dependencies only.
sudo -u ubuntu -- "$STAGING_DIR/.venv/bin/python" -m pip install \
    --no-cache-dir \
    -r "$STAGING_DIR/requirements.txt"

# Validate Python syntax, imports and configuration.
(
    cd "$STAGING_DIR"

    sudo -u ubuntu -- env PYTHONPATH=src \
        "$STAGING_DIR/.venv/bin/python" -c '
import yaml
from pathlib import Path
from log_archiver.main import main

config = yaml.safe_load(Path("config/config.yaml").read_text())
assert isinstance(config, dict)

print("Application imports and configuration validated.")
'
)

# Promote the validated staging directory to a release.
mv "$STAGING_DIR" "$RELEASE_DIR"

# Atomically switch the current release.
rm -f "$APP_DIR/current.new"
ln -s "$RELEASE_DIR" "$APP_DIR/current.new"
mv -Tf "$APP_DIR/current.new" "$CURRENT_LINK"

echo "Deployment successful: $RELEASE_ID"
echo "Active release: $(readlink -f "$CURRENT_LINK")"

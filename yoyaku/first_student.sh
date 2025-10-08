#!/usr/bin/env bash
set -euo pipefail

# first_student.sh
# Lightweight wrapper to start the YOYAKU app using mod_wsgi-express.
# Allows environment overrides and a dry-run mode for verification.

# Defaults (can be overridden with environment variables)
PORT="${HTTPS_PORT:-443}"
RUN_USER="${RUN_USER:-versear}"
RUN_GROUP="${RUN_GROUP:-versear}"
SERVER_NAME="${SERVER_NAME:-shuttlebus.kutc.kansai-u.ac.jp}"
SSL_CERT_FILE="${SSL_CERT_FILE:-/etc/ssl/versear-certs/shuttlebus.kutc.kansai-u.ac.jp.cer}"
SSL_KEY_FILE="${SSL_KEY_FILE:-/etc/ssl/versear-certs/shuttlebus.key}"
SSL_CHAIN_FILE="${SSL_CHAIN_FILE:-/etc/ssl/versear-certs/nii-odca4g7rsa.cer}"
PROCESSES="${PROCESSES:-4}"

DRY_RUN=0
EXTRA_ARGS=()

usage() {
	cat <<-USAGE
Usage: $0 [--help] [--dry-run] [--port PORT]

Options:
  --help       Show this help and exit
  --dry-run    Print the command that would be executed and exit
  --port N     Override the HTTPS port (default: $PORT)

Environment variables accepted: HTTPS_PORT, RUN_USER, RUN_GROUP, SERVER_NAME,
  SSL_CERT_FILE, SSL_KEY_FILE, SSL_CHAIN_FILE, PROCESSES

Example:
  HTTPS_PORT=8443 ./first_student.sh --dry-run
USAGE
}

# simple arg parsing for a couple options; passthrough others
while [[ ${#@} -gt 0 ]]; do
	case "$1" in
		--help)
			usage
			exit 0
			;;
		--dry-run)
			DRY_RUN=1
			shift
			;;
		--port)
			if [[ -n "${2-}" ]]; then
				PORT="$2"
				shift 2
			else
				echo "--port requires a value" >&2
				exit 2
			fi
			;;
		--port=*)
			PORT="${1#*=}"
			shift
			;;
		*)
			# preserve any other args (not used currently)
			EXTRA_ARGS+=("$1")
			shift
			;;
	esac
done

# Check that mod_wsgi-express is available
if ! command -v mod_wsgi-express >/dev/null 2>&1; then
    echo "WARNING: mod_wsgi-express not found in PATH. Falling back to gunicorn..." >&2
    if command -v gunicorn >/dev/null 2>&1; then
        echo "Starting Flask app with gunicorn on port ${PORT}..."
        if [[ ${DRY_RUN} -eq 1 ]]; then
            echo "DRY RUN: would run: gunicorn -w ${PROCESSES} -b 0.0.0.0:${PORT} main:application"
            exit 0
        fi
        exec gunicorn -w "${PROCESSES}" -b "0.0.0.0:${PORT}" main:application
    else
        echo "ERROR: Neither mod_wsgi-express nor gunicorn found. Install one of them." >&2
        exit 3
    fi
fi

CMD=(mod_wsgi-express start-server main.py
	--https-port "${PORT}"
	--user "${RUN_USER}"
	--group "${RUN_GROUP}"
	--https-only
	--server-name "${SERVER_NAME}"
	--ssl-certificate-file "${SSL_CERT_FILE}"
	--ssl-certificate-key-file "${SSL_KEY_FILE}"
	--ssl-certificate-chain-file "${SSL_CHAIN_FILE}"
	--processes "${PROCESSES}"
	--access-log
)

if [[ ${DRY_RUN} -eq 1 ]]; then
	printf 'DRY RUN: would run the following command:\n'
	printf ' %q' "${CMD[@]}"
	printf '\n'
	exit 0
fi

# If not root and sudo is available, use sudo to bind to low port / setuid user.
if [[ $(id -u) -ne 0 ]] && command -v sudo >/dev/null 2>&1; then
	echo "Not running as root — invoking with sudo to allow privileged port and user change."
	exec sudo "${CMD[@]}"
else
	exec "${CMD[@]}"
fi

#--user www-data \ca
#--group www-data --url-alias /appointments/static 
#./appointments/static
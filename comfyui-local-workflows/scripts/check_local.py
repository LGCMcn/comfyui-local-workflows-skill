#!/usr/bin/env python3
"""Read-only health check for a local ComfyUI server (GET /system_stats only)."""

import argparse
import ipaddress
import json
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

DEFAULT_URL = "http://127.0.0.1:8188"


def is_loopback(host):
    if not host:
        return False
    if host.lower() == "localhost":
        return True
    try:
        return ipaddress.ip_address(host).is_loopback
    except ValueError:
        return False


def gib(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    return round(value / (1024 ** 3), 2)


def fail(message, code=1):
    print(json.dumps({"ok": False, "error": message}, ensure_ascii=False, indent=2))
    return code


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default=DEFAULT_URL, help="Local ComfyUI base URL (default: %(default)s)")
    parser.add_argument("--timeout", type=float, default=3.0, help="Request timeout in seconds (default: %(default)s)")
    args = parser.parse_args(argv)

    if args.timeout <= 0:
        return fail("timeout must be greater than zero", 2)

    parsed = urlsplit(args.url)
    if parsed.scheme != "http" or not is_loopback(parsed.hostname):
        return fail("only an http://localhost or loopback-IP URL is allowed", 2)
    if parsed.username or parsed.password or parsed.query or parsed.fragment or parsed.path not in ("", "/"):
        return fail("URL credentials, query, fragment, and path prefixes are not supported", 2)

    base = "http://{}".format(parsed.netloc)
    endpoint = base + "/system_stats"
    request = Request(endpoint, headers={"Accept": "application/json"}, method="GET")
    try:
        with urlopen(request, timeout=args.timeout) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        return fail("ComfyUI returned HTTP {}".format(exc.code))
    except URLError as exc:
        reason = getattr(exc, "reason", "connection failed")
        return fail("could not reach local ComfyUI: {}".format(reason))
    except TimeoutError:
        return fail("request timed out")
    except (UnicodeDecodeError, json.JSONDecodeError):
        return fail("ComfyUI returned a non-JSON response")
    except OSError as exc:
        return fail("local request failed: {}".format(exc))

    if not isinstance(payload, dict):
        return fail("ComfyUI returned an unexpected response")

    system = payload.get("system")
    if not isinstance(system, dict):
        system = {}
    devices = payload.get("devices")
    if not isinstance(devices, list):
        devices = []

    safe_system = {}
    for key in ("comfyui_version", "python_version", "pytorch_version", "os"):
        value = system.get(key)
        if isinstance(value, (str, int, float)):
            safe_system[key] = value
    safe_system["ram_total_gib"] = gib(system.get("ram_total"))
    safe_system["ram_free_gib"] = gib(system.get("ram_free"))

    safe_devices = []
    for device in devices:
        if not isinstance(device, dict):
            continue
        row = {}
        for key in ("name", "type", "index"):
            value = device.get(key)
            if isinstance(value, (str, int, float)):
                row[key] = value
        row["vram_total_gib"] = gib(device.get("vram_total"))
        row["vram_free_gib"] = gib(device.get("vram_free"))
        safe_devices.append(row)

    print(json.dumps({
        "ok": True,
        "url": base,
        "status": "running",
        "system": safe_system,
        "devices": safe_devices,
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())

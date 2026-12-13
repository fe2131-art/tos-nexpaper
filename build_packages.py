#!/usr/bin/env python3
"""Rebuild the nexpaper TOS packages deterministically into dist/."""
import gzip, hashlib, io, json, re, tarfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent
KEY = 'nexpaper'; APP_ID = 'nexpaper-fe2131art'; VERSION = '1.17.1'
HOST_PORT = 18999; PUBLISHER = 'fe2131-art'
HELP_URL = 'https://github.com/DerKezorm/nexpaper'; OFFICIAL_URL = 'https://github.com/DerKezorm/nexpaper'
CATEGORY = 'Utilities'
PLATFORMS = ("x86_64", "aarch64")
DISCLOSURE = " Privacy policy: this package stores all application data only in its TOS data folder on this NAS. The packager collects no personal data. Retention period: data is retained only until the user deletes it in the application or uninstalls with data deletion; nothing is retained by the packager. User rights: users can access, correct and delete all of their data at any time through the application and the NAS file manager. Deletion channel: delete the data in the application, remove the app data folder in the NAS file manager, or uninstall with data deletion. Third-party sharing: no data is shared with third parties except as stated in the third-party API disclosure below, and the data actually sent at runtime is limited to what that disclosure states. Security measures: keep the NAS and this application updated, protect the NAS account with a strong password, and use the application on a trusted network as described above. Privacy policy URL: https://github.com/fe2131-art/tos-nexpaper#privacy-policy Licence: packaged unmodified from the official upstream Docker image under the AGPL-3.0 licence; the full licence text and attribution are in the public source repository https://github.com/fe2131-art/tos-nexpaper (upstream-LICENSE.txt) and all trademarks belong to their owners. Third-party API disclosure: nexpaper sends no telemetry or analytics, and text recognition (OCR) runs locally in the container with Tesseract. By default it asks GitHub at most once a day whether a newer release exists, only when an operator opens the About page or has a device that wants update notices, sending nothing but the question itself; the operator can switch it off at setup or later. The AI is off until the operator chooses a service (a local model in your own network or an internet service); only then are the text of a document's first two pages and the list of kinds sent to that service, and documents in personal vaults stay away unless the operator lets them in. Everything else is off until you configure it: the intake mailbox (IMAP), SMTP mail, OpenID Connect sign-in, importing from your Paperless-ngx, connections to other nex apps, web push to a browser you subscribed (Google, Apple, Mozilla or Microsoft push services, encrypted), API keys and the MCP server; only then is the relevant data sent to the provider you chose. The iPhone push relay is disabled in this package (NEXPAPER_PUSH_RELAY empty). The web UI at http://<NAS>:18999/ is plain HTTP on a trusted LAN only; creating the first (operator) account needs the setup code generated into data/SETUP_CODE.txt in the app data folder, and further accounts are by invitation or a sign-in provider you configure."
def config_ini(platform):
    cfg = {"id": APP_ID, "icon": f"/images/icons/{APP_ID}.svg",
        "publisher": PUBLISHER, "path": "http://${ip}:%d" % HOST_PORT,
        "exec": True, "open_path": True, "resize": True, "maxmin": True,
        "width": 0, "height": 0, "help": HELP_URL, "version": VERSION,
        "beta": False, "low_version": "TOS7.0", "category": [CATEGORY],
        "depend": ["DockerEngine"], "relation": ["docker", "DockerEngine"],
        "platform": platform, "official": OFFICIAL_URL,
        "application_type": "docker", "system_id": "", "package": "",
        "compose_project": APP_ID, "user": APP_ID,
        "allow_open_in_mobile": False}
    return json.dumps(cfg, indent=2, ensure_ascii=False) + "\n"
def inject(lang):
    block = DISCLOSURE.replace('"', "'")
    out = []
    for line in lang.splitlines():
        m = re.match(r'^(\s*descript\s*=\s*")(.*)("\s*)$', line)
        if m and "Privacy policy:" not in m.group(2):
            line = m.group(1) + m.group(2) + block + m.group(3)
        else:
            m2 = re.match(r"^(\s*descript\s*=\s*)(\S.*)$", line)
            if m2 and "Privacy policy:" not in m2.group(2):
                line = m2.group(1) + m2.group(2) + block
        out.append(line)
    return "\n".join(out) + ("\n" if lang.endswith("\n") else "")
def render_files(platform):
    src = ROOT / "src" / KEY
    lang = (src / f"{KEY}.lang").read_text(encoding="utf-8")
    assert "__PUBLISHER__" in lang
    lang = inject(lang).replace("__PUBLISHER__", PUBLISHER)
    compose = (src / "docker-compose.yml").read_text(encoding="utf-8")
    assert "__APP_ID__" in compose
    compose = compose.replace("__APP_ID__", APP_ID)
    icon = (src / f"{KEY}.svg").read_bytes()
    return {"config.ini": config_ini(platform), f"{APP_ID}.lang": lang,
            f"{APP_ID}.svg": icon, "docker-compose.yml": compose}
def write_tar(tar_path, files):
    with open(tar_path, "wb") as raw:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as gz:
            with tarfile.open(fileobj=gz, mode="w") as tar:
                for name in sorted(files):
                    data = files[name]
                    if isinstance(data, str):
                        data = data.encode("utf-8")
                    info = tarfile.TarInfo(name)
                    info.size = len(data); info.mtime = 0
                    info.uid = info.gid = 0
                    info.uname = info.gname = ""; info.mode = 0o644
                    tar.addfile(info, io.BytesIO(data))
def main():
    for platform in PLATFORMS:
        out = ROOT / "dist" / platform
        out.mkdir(parents=True, exist_ok=True)
        tar_path = out / f"{KEY}_{platform}.tar.gz"
        write_tar(tar_path, render_files(platform))
        print(tar_path, hashlib.sha256(tar_path.read_bytes()).hexdigest())
if __name__ == "__main__":
    main()

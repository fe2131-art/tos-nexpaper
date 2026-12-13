# nexpaper for TOS 7 (TerraMaster App Center package)

A TOS 7 Docker application package for nexpaper 1.17.1,
packaged unmodified from the official upstream Docker image.
Official site: https://github.com/DerKezorm/nexpaper
Help / documentation: https://github.com/DerKezorm/nexpaper
Source repository: https://github.com/fe2131-art/tos-nexpaper
Publisher: fe2131-art

## Package contents

The submitted package (`nexpaper-fe2131art.tar.gz`, attached to this
repository's Releases) contains exactly four files at the root:
`config.ini`, `nexpaper-fe2131art.lang`, `nexpaper-fe2131art.svg` and
`docker-compose.yml`, per Chapter 9 of the TOS 7 Application
Development Guide. This repository holds the package sources
(`src/`), the build script (`build_packages.py`) and the upstream
licence text (`upstream-LICENSE.txt`).

## Privacy policy

Privacy policy: this package stores all application data only in its TOS data folder on this NAS. The packager collects no personal data. Retention period: data is retained only until the user deletes it in the application or uninstalls with data deletion; nothing is retained by the packager. User rights: users can access, correct and delete all of their data at any time through the application and the NAS file manager. Deletion channel: delete the data in the application, remove the app data folder in the NAS file manager, or uninstall with data deletion. Third-party sharing: no data is shared with third parties except as stated in the third-party API disclosure below, and the data actually sent at runtime is limited to what that disclosure states. Security measures: keep the NAS and this application updated, protect the NAS account with a strong password, and use the application on a trusted network as described above. Privacy policy URL: https://github.com/fe2131-art/tos-nexpaper#privacy-policy Licence: packaged unmodified from the official upstream Docker image under the AGPL-3.0 licence; the full licence text and attribution are in the public source repository https://github.com/fe2131-art/tos-nexpaper (upstream-LICENSE.txt) and all trademarks belong to their owners. Third-party API disclosure: nexpaper sends no telemetry or analytics, and text recognition (OCR) runs locally in the container with Tesseract. By default it asks GitHub at most once a day whether a newer release exists, only when an operator opens the About page or has a device that wants update notices, sending nothing but the question itself; the operator can switch it off at setup or later. The AI is off until the operator chooses a service (a local model in your own network or an internet service); only then are the text of a document's first two pages and the list of kinds sent to that service, and documents in personal vaults stay away unless the operator lets them in. Everything else is off until you configure it: the intake mailbox (IMAP), SMTP mail, OpenID Connect sign-in, importing from your Paperless-ngx, connections to other nex apps, web push to a browser you subscribed (Google, Apple, Mozilla or Microsoft push services, encrypted), API keys and the MCP server; only then is the relevant data sent to the provider you chose. The iPhone push relay is disabled in this package (NEXPAPER_PUSH_RELAY empty). The web UI at http://<NAS>:18999/ is plain HTTP on a trusted LAN only; creating the first (operator) account needs the setup code generated into data/SETUP_CODE.txt in the app data folder, and further accounts are by invitation or a sign-in provider you configure.

## Licence

Upstream licence: AGPL-3.0
(full text in `upstream-LICENSE.txt`). This packaging is not
affiliated with or endorsed by the upstream project; all
trademarks belong to their owners.

## Third-party API disclosure

Third-party API disclosure: nexpaper sends no telemetry or analytics, and text recognition (OCR) runs locally in the container with Tesseract. By default it asks GitHub at most once a day whether a newer release exists, only when an operator opens the About page or has a device that wants update notices, sending nothing but the question itself; the operator can switch it off at setup or later. The AI is off until the operator chooses a service (a local model in your own network or an internet service); only then are the text of a document's first two pages and the list of kinds sent to that service, and documents in personal vaults stay away unless the operator lets them in. Everything else is off until you configure it: the intake mailbox (IMAP), SMTP mail, OpenID Connect sign-in, importing from your Paperless-ngx, connections to other nex apps, web push to a browser you subscribed (Google, Apple, Mozilla or Microsoft push services, encrypted), API keys and the MCP server; only then is the relevant data sent to the provider you chose. The iPhone push relay is disabled in this package (NEXPAPER_PUSH_RELAY empty). The web UI at http://<NAS>:18999/ is plain HTTP on a trusted LAN only; creating the first (operator) account needs the setup code generated into data/SETUP_CODE.txt in the app data folder, and further accounts are by invitation or a sign-in provider you configure.

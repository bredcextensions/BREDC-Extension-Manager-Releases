# BREDC Extension Manager

<img src="images/bredc-extension-manager.webp" alt="" width="64" height="64">

[Illustrated user guide](https://docs.bredc.com/extensions/extensions-components/bredc-extension-manager)

**1.18.0-rc14 · Public release candidate for Joomla 6 test sites · 26 December 2026**

[Download the installable source ZIP](https://raw.githubusercontent.com/bredcextensions/BREDC-Extension-Manager-Releases/979f55202c97277faa6b641da43b0a90c06b9296/dist/pkg_bredcextensions-1.18.0-rc14.zip) · [SHA-256](dist/pkg_bredcextensions-1.18.0-rc14.zip.sha256) · [Release notes](CHANGELOG.md) · [GPL v2 or later](COPYING.md)

## Install on a test site

Back up files and database together. In Joomla open **System → Install → Extensions → Install from URL**. Paste this raw link and choose **Check & Install**.

```
https://raw.githubusercontent.com/bredcextensions/BREDC-Extension-Manager-Releases/979f55202c97277faa6b641da43b0a90c06b9296/dist/pkg_bredcextensions-1.18.0-rc14.zip
```

SHA-256 is `f1044cca8bb625fd0276123f4f30d5ce381400eb2c514a3a883e629f438f16c8`.

Open **Components → BREDC Extension Manager** and refresh the catalogue. Check System and catalogue health for the version and policies. The 12-hour catalogue check is separate from automatic installation, which defaults to off. No customer account is needed.

This candidate registers [Joomla update XML](https://raw.githubusercontent.com/bredcextensions/BREDC-Extension-Manager-Releases/main/updates.xml). Earlier private builds need a manual upgrade first. Keep production sites on stable updates. Uninstalling the package removes manager history and settings. Restore the matching files and database backup for a full rollback.

## Data and support

The catalogue comes from BREDC.com. Downloads contact the release host. Network requests expose ordinary connection information to these services. The optional commercial email stays local. Review diagnostic text before sharing and omit credentials or personal information from issues.

[Extension policy](https://bredc.com/index.php?option=com_content&view=article&id=78) · Support at extensions@bredc.com

## Build from source

Extract the outer ZIP into a clean directory. Extract packages/com_bredcextensions.zip to component/, packages/mod_bredcextensions_status.zip to module/ and packages/plg_task_bredcextensions.zip to task/. Place [build.py](build.py) beside the package manifest, create dist/ and run `python3 build.py`. Only the Python standard library is needed.

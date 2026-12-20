"""Exercise Home Assistant's Marketplace installer with offline GitHub responses."""

from functools import partial
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import IsolatedAsyncioTestCase
from unittest.mock import AsyncMock, Mock
from zipfile import ZipFile

from homeassistant.components.marketplace.base import MarketplaceManager
from homeassistant.components.marketplace.exceptions import MarketplaceError
from homeassistant.components.marketplace.repositories.base import RepositoryManifest
from homeassistant.components.marketplace.repositories.integration import IntegrationRepository
from homeassistant.core import HomeAssistant

from tools.package_release import COMPONENT, FILENAME, ROOT, package

REPO = "vantech14/eaton-scantronic-alarm-monitor-control"
TAG = "v" + json.loads((ROOT / COMPONENT / "manifest.json").read_bytes())["version"]


class MarketplaceInstallation(IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.home = Path(self.enterContext(TemporaryDirectory()))
        self.folder = self.home / COMPONENT
        manager = Mock()
        manager.hass = HomeAssistant(str(self.home))
        manager.core.config_path = str(self.home)
        manager.configuration.plugin_path = "www/community"
        manager.configuration.theme_path = "themes"
        manager.repositories.list_installed = []
        manager.async_save_file = partial(MarketplaceManager.async_save_file, manager)
        manager.async_download_file = self.download = AsyncMock()
        repo = self.repo = IntegrationRepository(manager, REPO)
        repo.data.domain = COMPONENT.name
        repo.data.last_version = TAG
        repo.content.path.local = repo.localpath
        repo.content.path.remote = COMPONENT.as_posix()
        repo.update_repository = AsyncMock()
        repo.repository_manifest = RepositoryManifest.from_dict(
            json.loads((ROOT / "hacs.json").read_bytes())
        )

    async def test_install_and_upgrade(self):
        asset = package(TAG, self.home)
        self.download.return_value = asset.read_bytes()
        for existing in (False, True):
            with self.subTest(existing=existing):
                if existing:
                    (self.folder / "obsolete.py").touch()
                    self.repo.data.installed_version = "v0.5.3"
                await self.repo._async_write_version(version=TAG)
                request = self.download.await_args.args[0]
                self.assertEqual(request.path, f"{REPO}/releases/download/{TAG}/{FILENAME}")
                self.assertEqual(self.repo.data.installed_version, TAG)
                self.assertFalse((self.folder / "obsolete.py").exists())
                self.assertFalse((self.folder / "custom_components").exists())
                for name in ("manifest.json", "api.py", "alarm_control_panel.py",
                             "brand/icon.png", "translations/en.json"):
                    self.assertEqual((self.folder / name).read_bytes(),
                                     (ROOT / COMPONENT / name).read_bytes())
                self.assertEqual((self.folder / "LICENSE").read_bytes(), (ROOT / "LICENSE").read_bytes())

    async def test_failed_install_restores_manual_files(self):
        self.folder.mkdir(parents=True)
        old = self.folder / "manifest.json"
        old.write_text('{"version":"0.5.3"}')
        nested = BytesIO()
        with ZipFile(nested, "w") as archive:
            archive.write(ROOT / COMPONENT / "manifest.json", f"{COMPONENT}/manifest.json")
        for payload in (None, b"broken", nested.getvalue()):
            self.download.return_value = payload
            with self.assertRaises(MarketplaceError):
                await self.repo._async_write_version(version=TAG)
            self.assertEqual(json.loads(old.read_bytes())["version"], "0.5.3")

    def test_wrong_tag_rejected(self):
        with self.assertRaises(ValueError):
            package("v0.0.0", self.home)

    def test_readme(self):
        header = (ROOT / "README.md").read_text().split("<picture>")[0]
        buttons, badges = header.split("<!-- ha-marketplace:exclude-end -->")
        owner, name = REPO.split("/")
        self.assertIn(f"/marketplace_repository/?owner={owner}&repository={name}&category=integration", buttons)
        self.assertIn(f"/{REPO}/releases/latest/download/{FILENAME}", buttons)
        self.assertIn(f"/github/v/release/{REPO}", badges)
        for prefix in ("latest/", ""):
            self.assertIn(f"/github/downloads/{REPO}/{prefix}{FILENAME}.svg", badges)
        for workflow in ("validate", "tests", "marketplace"):
            self.assertIn(f"/workflows/{workflow}.yaml/badge.svg?branch=main", badges)

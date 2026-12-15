#!/usr/bin/env python3
"""Unit tests for Official vivo OriginOS 6 -> Infinix Note 30 (X6833B) port pipeline."""

import sys
import tempfile
import unittest
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_DIR / "scripts"))

import port_originos6 as pvo


class TestOriginOS6Port(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.work = Path(self.tmp.name)
        (self.work / "system" / "system" / "bin").mkdir(parents=True)
        (self.work / "system" / "system" / "etc" / "init" / "hw").mkdir(parents=True)
        (self.work / "system" / "system" / "etc" / "selinux" / "mapping").mkdir(parents=True)
        (self.work / "system" / "system" / "priv-app" / "VivoFindPhone").mkdir(parents=True)
        (self.work / "product" / "etc" / "selinux").mkdir(parents=True)
        (self.work / "system_ext" / "etc" / "vintf").mkdir(parents=True)
        (self.work / "system_ext" / "etc" / "selinux").mkdir(parents=True)
        (self.work / "vgc" / "etc").mkdir(parents=True)
        (self.work / "config").mkdir(parents=True)

        (self.work / "system" / "system" / "priv-app" / "VivoFindPhone" / "app.apk").write_bytes(b"PK")
        (self.work / "vgc" / "etc" / "vgc.prop").write_text("ro.vgc.test=1\n", encoding="utf-8")
        (self.work / "system" / "system" / "build.prop").write_text("ro.vendor.radio.5g=1\n", encoding="utf-8")
        (self.work / "product" / "etc" / "build.prop").write_text("ro.product.product.device=PD2408\n", encoding="utf-8")
        (self.work / "system_ext" / "etc" / "vintf" / "manifest.xml").write_text(
            "<manifest version=\"1.0\" type=\"framework\">\n</manifest>\n", encoding="utf-8"
        )

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_debloat_and_vgc_merge(self) -> None:
        stats: dict = {}
        pvo.apply_debloat(self.work, REPO_DIR / "config" / "debloat.txt", stats)
        self.assertFalse((self.work / "system" / "system" / "priv-app" / "VivoFindPhone").exists())
        merged = pvo.merge_vivo_extra_partitions(self.work, stats)
        self.assertEqual(merged, ["vgc"])
        self.assertTrue((self.work / "system" / "vgc" / "etc" / "vgc.prop").exists())

    def test_props_and_selinux_mapping(self) -> None:
        stats: dict = {}
        pvo.patch_props(self.work, stats, is_64bit_only=True, performance_build=True)
        txt = (self.work / "system" / "system" / "build.prop").read_text(encoding="utf-8")
        self.assertIn("ro.zygote=zygote64", txt)
        self.assertIn("ro.nfc.get_caps_supported=false", txt)
        pvo.patch_selinux_mapping_31(self.work, REPO_DIR, stats)
        self.assertTrue((self.work / "system" / "system" / "etc" / "selinux" / "mapping" / "31.0.cil").exists())


if __name__ == "__main__":
    unittest.main()

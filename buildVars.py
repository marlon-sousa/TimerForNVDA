# Build customizations
# Change this file instead of sconstruct or manifest files, whenever possible.

from site_scons.site_tools.NVDATool.typings import AddonInfo, BrailleTables, SymbolDictionaries
from site_scons.site_tools.NVDATool.utils import _


addon_info = AddonInfo(
    addon_name="TimerForNVDA",
    # Translators: Summary/title for this add-on.
    addon_summary=_("Simple Timer and stopwatch for NVDA"),
    # Translators: Long description for this add-on in add-on store.
    addon_description=_("""This addon brings a fast, functional ande simple implementation of timer and stopwatch to be used with NVDA.
Start a timer or stopwatch, using the time unit and reporting modes you need.
Choose between speech, sound or no reporters.
Monitor progress through reporters, settings dialog or anywhere using NVDA commands.
Control timer and stopwatch from anywhere using NVDA commands."""),
    # Translators: what's new text for this add-on version shown in add-on store.
    addon_changelog=_("""NVDA 2026.1 compatibility."""),
    addon_version="1.7.0",
    addon_author="Marlon Brandão de Sousa <marlon.bsousa@gmail.com>",
    addon_url="https://github.com/marlon-sousa/TimerForNVDA",
    addon_sourceURL="https://github.com/marlon-sousa/TimerForNVDA",
    addon_docFileName="readme.html",
    addon_minimumNVDAVersion="2022.1",
    addon_lastTestedNVDAVersion="2026.1.0",
    addon_updateChannel=None,
    addon_license="Mit License",
    addon_licenseURL="https://github.com/marlon-sousa/TimerForNVDA/blob/main/LICENSE",
)


pythonSources: list[str] = ["addon/globalPlugins/TimerForNVDA/*.py"]
i18nSources: list[str] = pythonSources + ["buildVars.py"]

# Paths are relative to the addon directory when building the bundle.
excludedFiles: list[str] = [
    "doc/*/contributing*.*",
    "doc/*/*.tpl.md",
]

baseLanguage: str = "en"
markdownExtensions: list[str] = []

brailleTables: BrailleTables = {}
symbolDictionaries: SymbolDictionaries = {}

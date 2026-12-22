"""Fyller i det som Capacitors standardprojekt saknar: platsbehörighet, bakgrundsläge, ikon och startbild."""
import glob, plistlib, shutil

APP = "ios/App/App/"
with open(APP + "Info.plist", "rb") as f:
    info = plistlib.load(f)
info.update({
    "CFBundleDevelopmentRegion": "sv",
    "CFBundleDisplayName": "Promenix",
    "NSLocationWhenInUseUsageDescription": "Promenix ritar vägen du går medan en promenad spelas in, även när skärmen är låst. Platsen sparas bara i din telefon.",
    "NSLocationAlwaysAndWhenInUseUsageDescription": "Promenix ritar vägen du går medan en promenad spelas in, även när skärmen är låst. Platsen sparas bara i din telefon.",
    "UIBackgroundModes": ["location"],
    "UIFileSharingEnabled": True,
    "LSSupportsOpeningDocumentsInPlace": True,
    "UIStatusBarStyle": "UIStatusBarStyleLightContent",
    "UIUserInterfaceStyle": "Light",
    "UISupportedInterfaceOrientations": ["UIInterfaceOrientationPortrait"],
    "ITSAppUsesNonExemptEncryption": False,
})
with open(APP + "Info.plist", "wb") as f:
    plistlib.dump(info, f)

shutil.copy("app-icon.png", APP + "Assets.xcassets/AppIcon.appiconset/AppIcon-512@2x.png")
splashes = glob.glob(APP + "Assets.xcassets/Splash.imageset/*.png")
for p in splashes:
    shutil.copy("splash.png", p)
assert splashes, "Hittade inga startbilder"
print("iOS-projektet är klart")

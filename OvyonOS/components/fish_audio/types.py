"""Type definitions for the Fish Audio integration."""

from fishaudio import AsyncFishAudio

from OvyonOS.config_entries import ConfigEntry

type FishAudioConfigEntry = ConfigEntry[AsyncFishAudio]

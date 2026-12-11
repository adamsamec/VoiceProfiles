# Copyright 2025 Adam Samec <adam.samec@gmail.com>
# This add-on is free software, licensed under the terms of the GNU General Public License (version 2). see <https://www.gnu.org/licenses/gpl-2.0.html>.

import addonHandler
import globalPluginHandler
from globalCommands import SCRCAT_SPEECH
import scriptHandler
import config
import gui

from .settingsDialogs import OptionsPanel
from .voiceProfiles import VoiceProfiles

addonHandler.initTranslation()

class GlobalPlugin(globalPluginHandler.GlobalPlugin):

	scriptCategory = SCRCAT_SPEECH

	def __init__(self):
		super(GlobalPlugin, self).__init__()

		gui.settingsDialogs.NVDASettingsDialog.categoryClasses.append(OptionsPanel)
		self.app = VoiceProfiles()
		config.post_configProfileSwitch.register(self.app.handleProfileSwitch)

	def terminate(self):
		self.app.terminate()
		config.post_configProfileSwitch.unregister(self.app.handleProfileSwitch)

	def __terminate__(self):
		self.terminate()
		super(GlobalPlugin, self).__terminate__()
		gui.settingsDialogs.NVDASettingsDialog.categoryClasses.remove(OptionsPanel)

	@scriptHandler.script(
		gesture="kb:NVDA+Alt+P",
		# Translators: Switch to the next voice profile gesture description for the Input gestures settings dialog
		description=_("Switches to the next voice profile"),
	)
	def script_switchToNextVoiceProfile(self, gesture):
		self.app.switchToNextVoiceProfile()

	@scriptHandler.script(
		gesture="kb:NVDA+Alt+Shift+P",
		# Translators: Switch to the previous voice profile gesture description for the Input gestures settings dialog
		description=_("Switches to the previous voice profile"),
	)
	def script_switchToPrevVoiceProfile(self, gesture):
		self.app.switchToPrevVoiceProfile()

	@scriptHandler.script(
		gesture="kb:NVDA+Alt+V",
		# Translators: Select a voice profile gesture description for the Input gestures settings dialog
		description=_("Shows the dialog for selecting a voice profile"),
	)
	def script_showSelectVoiceProfileDialog(self, gesture):
		self.app.showSelectVoiceProfileDialog()

import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).with_name("patch-preview-carousel.py")
spec = importlib.util.spec_from_file_location("preview_patch", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

FIXTURE = '''import androidx.compose.foundation.clickable
private fun GameModeHomeScreen() {
    var selectedTab by remember { mutableStateOf("HOME") }
    StatusChip("STANDBY", false)
    when (selectedTab) {
                "SETTINGS" -> AutoUpdateScreen()
                "HISTORY" -> SessionHistoryScreen()
                "SIGN UP" -> SignupScreen()
    }
    Text("CORE CONTROL")
}
@Composable
private fun SignupScreen() {
                else -> "Details validated. Account creation needs the authentication service to be connected."
    valid = fullName.isNotBlank() && android.util.Patterns.EMAIL_ADDRESS.matcher(email).matches() && password.length >= 8 && password == confirmPassword
    SECURITY NOTE • Account details are not sent or stored in this preview. Connect a secure authentication backend before enabling real sign-up.
}
@Composable
private fun GamesLibraryScreen() {
    LazyColumn { items(10) { Text("Game") } }
}
@Composable
private fun InfoPanel() {}
'''

class PreviewCarouselTests(unittest.TestCase):
    def test_adds_preview_mode_and_central_swipeable_carousel(self):
        result = module.transform_main_activity(FIXTURE)
        self.assertIn("PREVIEW MODE", result)
        self.assertIn("GameCarousel(", result)
        self.assertIn("detectHorizontalDragGestures", result)
        self.assertIn("PreviewLockedScreen", result)

    def test_replaces_vertical_game_list_with_carousel(self):
        result = module.transform_main_activity(FIXTURE)
        games = result.split("private fun GamesLibraryScreen()", 1)[1].split("@Composable", 1)[0]
        self.assertNotIn("LazyColumn", games)
        self.assertIn("GameCarousel(", games)

if __name__ == "__main__":
    unittest.main()

from pathlib import Path
import re

def transform_main_activity(source: str) -> str:
    def rep(old, new, label):
        nonlocal source
        if old not in source:
            raise ValueError("Missing " + label + " anchor in MainActivity.kt")
        source = source.replace(old, new, 1)

    if "detectHorizontalDragGestures" not in source:
        rep("import androidx.compose.foundation.clickable\n",
            "import androidx.compose.foundation.clickable\nimport androidx.compose.foundation.gestures.detectHorizontalDragGestures\nimport androidx.compose.ui.input.pointer.pointerInput\n",
            "gesture imports")
    rep('    var selectedTab by remember { mutableStateOf("HOME") }',
        '    var selectedTab by remember { mutableStateOf("HOME") }\n    var isRegistered by remember { mutableStateOf(context.getSharedPreferences("gamemode_access", 0).getBoolean("registered", false)) }',
        "registration state")

    status = re.search(r'(?m)^(\s*)StatusChip\(.*\)$', source)
    if not status:
        raise ValueError("Home status chip not found")
    line, indent = status.group(0), status.group(1)
    source = source[:status.start()] + line + "\n" + indent + 'if (!isRegistered) Text("PREVIEW MODE", color = Color(0xFFFFC66D), fontSize = 8.sp, fontWeight = FontWeight.Bold, letterSpacing = 1.sp)' + source[status.end():]

    rep('                "SETTINGS" -> AutoUpdateScreen()',
        '                "SETTINGS" -> if (isRegistered) AutoUpdateScreen() else PreviewLockedScreen { selectedTab = "SIGN UP" }',
        "Settings gate")
    rep('                "HISTORY" -> SessionHistoryScreen()',
        '                "HISTORY" -> if (isRegistered) SessionHistoryScreen() else PreviewLockedScreen { selectedTab = "SIGN UP" }\n                "PROFILES" -> if (isRegistered) ProfilesScreen() else PreviewLockedScreen { selectedTab = "SIGN UP" }',
        "History and Profiles gates")
    rep('                "SIGN UP" -> SignupScreen()',
        '''                "SIGN UP" -> SignupScreen { name, email ->
                    context.getSharedPreferences("gamemode_access", 0).edit()
                        .putBoolean("registered", true).putString("display_name", name)
                        .putString("email", email).apply()
                    isRegistered = true
                    selectedTab = "HOME"
                }''',
        "sign-up callback")

    core = re.search(r'(?m)^(\s*)Text\("CORE CONTROL".*\)$', source)
    if not core:
        raise ValueError("Core Control heading not found")
    line, indent = core.group(0), core.group(1)
    source = source[:core.start()] + line + "\n" + indent + 'GameCarousel(Modifier.fillMaxWidth().height(58.dp))' + source[core.end():]
    source = source.replace('Box(Modifier.size(205.dp), contentAlignment = Alignment.Center)', 'Box(Modifier.size(174.dp), contentAlignment = Alignment.Center)', 1)

    start = source.find('@Composable\nprivate fun GamesLibraryScreen()')
    end = source.find('@Composable\nprivate fun InfoPanel', start)
    if start < 0 or end < 0:
        raise ValueError("GamesLibraryScreen boundary not found")
    source = source[:start] + '''@Composable
private fun GamesLibraryScreen() {
    Column(Modifier.fillMaxSize().clip(RoundedCornerShape(10.dp))
        .background(Brush.linearGradient(listOf(Color(0xFF10243A), Panel)))
        .border(1.dp, Color(0xFF21445F), RoundedCornerShape(10.dp)).padding(16.dp),
        verticalArrangement = Arrangement.Center, horizontalAlignment = Alignment.CenterHorizontally) {
        Text("GAME LIBRARY", color = Cyan, fontSize = 13.sp, fontWeight = FontWeight.Bold, letterSpacing = 1.8.sp)
        Text("Swipe horizontally to browse installed launchable apps", color = Muted, fontSize = 9.sp)
        Spacer(Modifier.height(16.dp))
        GameCarousel(Modifier.fillMaxWidth().weight(1f))
    }
}

''' + source[end:]

    rep('private fun SignupScreen() {', 'private fun SignupScreen(onAccountCreated: (String, String) -> Unit) {', "SignupScreen signature")
    rep('Details validated. Account creation needs the authentication service to be connected.',
        'Local preview profile created. Online authentication is not connected.', "local profile feedback")
    rep('valid = fullName.isNotBlank() && android.util.Patterns.EMAIL_ADDRESS.matcher(email).matches() && password.length >= 8 && password == confirmPassword\n',
        'valid = fullName.isNotBlank() && android.util.Patterns.EMAIL_ADDRESS.matcher(email).matches() && password.length >= 8 && password == confirmPassword\n            if (valid) onAccountCreated(fullName.trim(), email.trim())\n',
        "local profile completion")
    rep('SECURITY NOTE • Account details are not sent or stored in this preview. Connect a secure authentication backend before enabling real sign-up.',
        'LOCAL PREVIEW PROFILE • Name and email stay on this device; password is not saved. Online authentication and account sync are not connected.',
        "local profile security note")

    additions = r'''@Composable
private fun PreviewLockedScreen(onSignUp: () -> Unit) {
    Column(Modifier.fillMaxSize().clip(RoundedCornerShape(10.dp))
        .background(Brush.linearGradient(listOf(Color(0xFF10243A), Panel)))
        .border(1.dp, Color(0xFF21445F), RoundedCornerShape(10.dp)).padding(22.dp),
        verticalArrangement = Arrangement.Center, horizontalAlignment = Alignment.CenterHorizontally) {
        Text("PREVIEW MODE", color = Color(0xFFFFC66D), fontSize = 10.sp, fontWeight = FontWeight.Bold)
        Spacer(Modifier.height(10.dp))
        Text("UNLOCK FULL GAMEMODE", color = Cyan, fontSize = 16.sp, fontWeight = FontWeight.Black)
        Text("Home and installed-app browsing are available to guests. Create a local preview profile to open Profiles, History and Update Centre in this prototype.", color = Muted, fontSize = 10.sp, textAlign = TextAlign.Center)
        Spacer(Modifier.height(16.dp))
        Box(Modifier.clip(RoundedCornerShape(7.dp)).background(Color(0xFF103A52)).border(1.dp, Cyan, RoundedCornerShape(7.dp)).clickable { onSignUp() }.padding(horizontal = 22.dp, vertical = 12.dp)) {
            Text("SIGN UP TO UNLOCK", color = White, fontSize = 10.sp, fontWeight = FontWeight.Bold)
        }
    }
}

@Composable
private fun ProfilesScreen() {
    Column(Modifier.fillMaxSize().clip(RoundedCornerShape(10.dp)).background(Panel)
        .border(1.dp, Color(0xFF21445F), RoundedCornerShape(10.dp)).padding(18.dp),
        verticalArrangement = Arrangement.Center) {
        Text("PERFORMANCE PROFILES", color = Cyan, fontSize = 13.sp, fontWeight = FontWeight.Bold)
        Text("Saved in-app preferences only. Standard Android apps cannot directly set CPU/GPU clocks or thermal limits.", color = Muted, fontSize = 9.sp)
        Spacer(Modifier.height(14.dp))
        listOf("PERFORMANCE", "BALANCED", "BATTERY SAVER").forEach { profile ->
            Text("◈  " + profile, Modifier.fillMaxWidth().padding(vertical = 7.dp)
                .clip(RoundedCornerShape(6.dp)).background(Color(0xFF10243A)).padding(12.dp),
                color = White, fontSize = 10.sp, fontWeight = FontWeight.Bold)
        }
    }
}

@Composable
private fun GameCarousel(modifier: Modifier = Modifier) {
    val context = LocalContext.current
    val games = remember {
        context.packageManager.queryIntentActivities(Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_LAUNCHER), 0)
            .mapNotNull { item ->
                val pkg = item.activityInfo.packageName
                if (pkg == context.packageName) null else pkg to (item.loadLabel(context.packageManager)?.toString() ?: pkg)
            }.distinctBy { it.first }.sortedBy { it.second.lowercase() }
    }
    var selectedIndex by remember { mutableStateOf(0) }
    val selected = games.getOrNull(selectedIndex)
    val previous = if (games.isNotEmpty()) games[(selectedIndex - 1 + games.size) % games.size] else null
    val next = if (games.isNotEmpty()) games[(selectedIndex + 1) % games.size] else null
    Column(modifier, horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.Center) {
        Row(Modifier.fillMaxWidth().pointerInput(games.size, selectedIndex) {
            var dragTotal = 0f
            detectHorizontalDragGestures(onDragEnd = {
                if (games.isNotEmpty() && dragTotal < -35f) selectedIndex = (selectedIndex + 1) % games.size
                else if (games.isNotEmpty() && dragTotal > 35f) selectedIndex = (selectedIndex - 1 + games.size) % games.size
                dragTotal = 0f
            }) { _, amount -> dragTotal += amount }
        }, verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.Center) {
            Text(previous?.second?.uppercase() ?: "", Modifier.weight(1f), color = Muted, fontSize = 7.sp, textAlign = TextAlign.Center, maxLines = 1)
            Column(Modifier.weight(2f).clip(RoundedCornerShape(9.dp)).background(Color(0xFF102F49))
                .border(1.dp, Cyan.copy(alpha = .75f), RoundedCornerShape(9.dp)).padding(horizontal = 8.dp, vertical = 5.dp),
                horizontalAlignment = Alignment.CenterHorizontally) {
                Text("◈", color = Cyan, fontSize = 18.sp)
                Text(selected?.second?.uppercase() ?: "NO LAUNCHABLE APPS", color = White, fontSize = 8.sp, fontWeight = FontWeight.Bold, textAlign = TextAlign.Center, maxLines = 1)
                Text("SELECTED GAME", color = Cyan, fontSize = 6.sp, letterSpacing = 1.sp)
            }
            Text(next?.second?.uppercase() ?: "", Modifier.weight(1f), color = Muted, fontSize = 7.sp, textAlign = TextAlign.Center, maxLines = 1)
        }
        if (selected != null) {
            Spacer(Modifier.height(3.dp))
            Box(Modifier.clip(RoundedCornerShape(5.dp)).background(Color(0xFF103A52))
                .border(1.dp, Cyan, RoundedCornerShape(5.dp)).clickable {
                    context.packageManager.getLaunchIntentForPackage(selected.first)?.let { launch -> context.startActivity(launch) }
                }.padding(horizontal = 14.dp, vertical = 5.dp)) {
                Text("LAUNCH SELECTED GAME", color = White, fontSize = 7.sp, fontWeight = FontWeight.Bold)
            }
            Text("SWIPE LEFT / RIGHT  •  " + (selectedIndex + 1) + " OF " + games.size, color = Muted, fontSize = 6.sp)
        } else {
            Text("NO LAUNCHABLE APPS FOUND", color = Muted, fontSize = 7.sp)
        }
    }
}

'''
    rep('@Composable\nprivate fun InfoPanel', additions + '@Composable\nprivate fun InfoPanel', "preview and carousel composables")
    return source


def patch_project(root: Path) -> None:
    target = root / "source/gamemode/app/src/main/java/com/gamemode/app/MainActivity.kt"
    if not target.exists():
        raise FileNotFoundError("Expected Android activity not found: " + str(target))
    target.write_text(transform_main_activity(target.read_text(encoding="utf-8")), encoding="utf-8")
    print("Applied guest preview gating and swipeable central game carousel.")


if __name__ == "__main__":
    patch_project(Path("."))

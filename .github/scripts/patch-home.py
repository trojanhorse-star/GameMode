from pathlib import Path

target = Path("source/gamemode/app/src/main/java/com/gamemode/app/MainActivity.kt")
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(r'''package com.gamemode.app

import android.os.Bundle
import android.content.Intent
import androidx.compose.ui.platform.LocalContext
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

private val Night = Color(0xFF050B16)
private val Panel = Color(0xFF0B1728)
private val Cyan = Color(0xFF36E5FF)
private val Blue = Color(0xFF398BFF)
private val Muted = Color(0xFF7791AB)
private val White = Color(0xFFEAF8FF)

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent { MaterialTheme { GameModeHomeScreen() } }
    }
}

@Composable
private fun GameModeHomeScreen() {
    var active by remember { mutableStateOf(false) }
    var selectedProfile by remember { mutableStateOf("PERFORMANCE") }
    var selectedTab by remember { mutableStateOf("HOME") }
    val profiles = listOf("PERFORMANCE", "BALANCED", "BATTERY")
    val tabs = listOf("HOME", "GAMES", "PROFILES", "HISTORY", "SETTINGS", "SIGN UP")

    Box(
        Modifier.fillMaxSize().background(
            Brush.linearGradient(listOf(Color(0xFF071426), Night, Color(0xFF02060D)))
        ).padding(horizontal = 18.dp, vertical = 12.dp)
    ) {
        Column(Modifier.fillMaxSize()) {
            Row(
                Modifier.fillMaxWidth().height(42.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                Text("◈", color = Cyan, fontSize = 25.sp, fontWeight = FontWeight.Bold)
                Spacer(Modifier.width(9.dp))
                Column {
                    Text("GAME MODE", color = White, fontSize = 16.sp, fontWeight = FontWeight.Black, letterSpacing = 2.sp)
                    Text("ANDROID PERFORMANCE INTERFACE", color = Muted, fontSize = 8.sp, letterSpacing = 1.5.sp)
                }
                Spacer(Modifier.weight(1f))
                StatusChip(if (active) "ACTIVE" else "STANDBY", active)
                Spacer(Modifier.width(10.dp))
                Text("⚙", color = Cyan, fontSize = 20.sp)
            }

            Spacer(Modifier.height(10.dp))
            when (selectedTab) {
                "GAMES" -> GamesLibraryScreen()
                "SETTINGS" -> AutoUpdateScreen()
                "SIGN UP" -> SignupScreen()
                else -> {
            Row(Modifier.weight(1f).fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                InfoPanel(
                    title = "SYSTEM TELEMETRY",
                    modifier = Modifier.weight(1.02f).fillMaxHeight()
                ) {
                    MetricLine("CPU TEMP", "—", "Awaiting sensor")
                    MetricLine("BATTERY", "—", "Live reading unavailable")
                    MetricLine("MEMORY", "—", "Awaiting permission")
                    MetricLine("NETWORK", "—", "Not measured")
                    Spacer(Modifier.weight(1f))
                    Text("LIVE DEVICE DATA WILL APPEAR HERE", color = Muted, fontSize = 8.sp, letterSpacing = 1.sp)
                }

                Column(
                    Modifier.weight(1.42f).fillMaxHeight(),
                    horizontalAlignment = Alignment.CenterHorizontally,
                    verticalArrangement = Arrangement.Center
                ) {
                    Text("CORE CONTROL", color = Muted, fontSize = 9.sp, letterSpacing = 2.sp)
                    Spacer(Modifier.height(2.dp))
                    Box(Modifier.size(205.dp), contentAlignment = Alignment.Center) {
                        CoreRings(active)
                        Column(horizontalAlignment = Alignment.CenterHorizontally) {
                            Text(if (active) "◉" else "◇", color = if (active) Cyan else Blue, fontSize = 44.sp)
                            Text(if (active) "ENGAGED" else "STANDBY", color = White, fontSize = 13.sp, fontWeight = FontWeight.Bold, letterSpacing = 2.sp)
                            Text("GAME SESSION CONTROL", color = Muted, fontSize = 7.sp, letterSpacing = 1.sp)
                        }
                    }
                    Spacer(Modifier.height(4.dp))
                    Box(
                        Modifier.clip(RoundedCornerShape(8.dp))
                            .background(if (active) Brush.horizontalGradient(listOf(Color(0xFF075A69), Color(0xFF123C72))) else Brush.horizontalGradient(listOf(Color(0xFF10304C), Color(0xFF10213B))))
                            .border(1.dp, Cyan.copy(alpha = .65f), RoundedCornerShape(8.dp))
                            .clickable { active = !active }
                            .padding(horizontal = 30.dp, vertical = 11.dp),
                        contentAlignment = Alignment.Center
                    ) {
                        Text(if (active) "STOP PREVIEW SESSION" else "ACTIVATE GAME MODE", color = White, fontSize = 10.sp, fontWeight = FontWeight.Bold, letterSpacing = 1.sp)
                    }
                    Spacer(Modifier.height(8.dp))
                    Text("SELECT PERFORMANCE PROFILE", color = Muted, fontSize = 8.sp, letterSpacing = 1.2.sp)
                    Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                        profiles.forEach { profile ->
                            val chosen = profile == selectedProfile
                            Box(
                                Modifier.clip(RoundedCornerShape(5.dp))
                                    .background(if (chosen) Color(0xFF123A54) else Panel)
                                    .border(1.dp, if (chosen) Cyan else Color(0xFF1B344D), RoundedCornerShape(5.dp))
                                    .clickable { selectedProfile = profile }
                                    .padding(horizontal = 9.dp, vertical = 7.dp)
                            ) {
                                Text(profile, color = if (chosen) Cyan else Muted, fontSize = 8.sp, fontWeight = FontWeight.Bold)
                            }
                        }
                    }
                }

                InfoPanel(
                    title = "SYSTEM LOG",
                    modifier = Modifier.weight(1.02f).fillMaxHeight()
                ) {
                    LogLine("18:32:04", "HUD interface initialized", true)
                    LogLine("18:32:05", "Landscape layout active", true)
                    LogLine("18:32:06", "Waiting for game selection", false)
                    LogLine("—", "Performance services not connected", false)
                    Spacer(Modifier.weight(1f))
                    Text("PREVIEW MODE • NO DEVICE TUNING", color = Color(0xFFFFC66D), fontSize = 8.sp, letterSpacing = .7.sp)
                }
            }
                }
            }

            Spacer(Modifier.height(10.dp))
            Row(
                Modifier.fillMaxWidth().height(42.dp)
                    .clip(RoundedCornerShape(9.dp))
                    .background(Color(0xFF091626))
                    .border(1.dp, Color(0xFF18344D), RoundedCornerShape(9.dp))
                    .padding(horizontal = 8.dp),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.SpaceEvenly
            ) {
                tabs.forEach { tab ->
                    val chosen = tab == selectedTab
                    Box(
                        Modifier.clip(RoundedCornerShape(6.dp))
                            .background(if (chosen) Color(0xFF10344B) else Color.Transparent)
                            .clickable { selectedTab = tab }
                            .padding(horizontal = 15.dp, vertical = 8.dp)
                    ) {
                        Text(tab, color = if (chosen) Cyan else Muted, fontSize = 9.sp, fontWeight = FontWeight.Bold, letterSpacing = .8.sp)
                    }
                }
            }
            Spacer(Modifier.height(4.dp))
            Text(
                "UI PREVIEW BUILD  •  METRICS ARE NOT YET CONNECTED TO ANDROID SERVICES",
                Modifier.fillMaxWidth(),
                color = Color(0xFF55718A),
                fontSize = 7.sp,
                textAlign = TextAlign.Center,
                letterSpacing = .7.sp
            )
        }
    }
}


@Composable
private fun SignupScreen() {
    var fullName by remember { mutableStateOf("") }
    var email by remember { mutableStateOf("") }
    var password by remember { mutableStateOf("") }
    var confirmPassword by remember { mutableStateOf("") }
    var feedback by remember { mutableStateOf("") }
    var valid by remember { mutableStateOf(false) }

    Column(
        Modifier.fillMaxSize().clip(RoundedCornerShape(10.dp))
            .background(Brush.linearGradient(listOf(Color(0xFF10243A), Panel)))
            .border(1.dp, Color(0xFF21445F), RoundedCornerShape(10.dp))
            .padding(horizontal = 22.dp, vertical = 12.dp),
        verticalArrangement = Arrangement.Center
    ) {
        Text("CREATE YOUR ACCOUNT", color = Cyan, fontSize = 15.sp, fontWeight = FontWeight.Black, letterSpacing = 1.8.sp)
        Text("Join the GameMode experience", color = Muted, fontSize = 9.sp)
        Spacer(Modifier.height(12.dp))
        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            Column(Modifier.weight(1f)) {
                Text("FULL NAME", color = Muted, fontSize = 8.sp, letterSpacing = 1.sp)
                androidx.compose.material3.OutlinedTextField(value = fullName, onValueChange = { fullName = it; feedback = "" }, modifier = Modifier.fillMaxWidth(), singleLine = true, placeholder = { Text("Your name") })
            }
            Column(Modifier.weight(1f)) {
                Text("EMAIL ADDRESS", color = Muted, fontSize = 8.sp, letterSpacing = 1.sp)
                androidx.compose.material3.OutlinedTextField(value = email, onValueChange = { email = it.trim(); feedback = "" }, modifier = Modifier.fillMaxWidth(), singleLine = true, placeholder = { Text("name@example.com") })
            }
        }
        Spacer(Modifier.height(8.dp))
        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            Column(Modifier.weight(1f)) {
                Text("PASSWORD", color = Muted, fontSize = 8.sp, letterSpacing = 1.sp)
                androidx.compose.material3.OutlinedTextField(value = password, onValueChange = { password = it; feedback = "" }, modifier = Modifier.fillMaxWidth(), singleLine = true, visualTransformation = androidx.compose.ui.text.input.PasswordVisualTransformation(), placeholder = { Text("At least 8 characters") })
            }
            Column(Modifier.weight(1f)) {
                Text("CONFIRM PASSWORD", color = Muted, fontSize = 8.sp, letterSpacing = 1.sp)
                androidx.compose.material3.OutlinedTextField(value = confirmPassword, onValueChange = { confirmPassword = it; feedback = "" }, modifier = Modifier.fillMaxWidth(), singleLine = true, visualTransformation = androidx.compose.ui.text.input.PasswordVisualTransformation(), placeholder = { Text("Re-enter password") })
            }
        }
        Spacer(Modifier.height(8.dp))
        Text("Use at least 8 characters. Your password should be unique.", color = Muted, fontSize = 8.sp)
        Spacer(Modifier.height(10.dp))
        Box(Modifier.fillMaxWidth().clip(RoundedCornerShape(7.dp)).background(Color(0xFF103A52)).border(1.dp, Cyan, RoundedCornerShape(7.dp)).clickable {
            feedback = when {
                fullName.isBlank() -> "Enter your name."
                !android.util.Patterns.EMAIL_ADDRESS.matcher(email).matches() -> "Enter a valid email address."
                password.length < 8 -> "Password must contain at least 8 characters."
                password != confirmPassword -> "The passwords do not match."
                else -> "Details validated. Account creation needs the authentication service to be connected."
            }
            valid = fullName.isNotBlank() && android.util.Patterns.EMAIL_ADDRESS.matcher(email).matches() && password.length >= 8 && password == confirmPassword
        }.padding(vertical = 12.dp), contentAlignment = Alignment.Center) {
            Text("CREATE ACCOUNT", color = White, fontSize = 10.sp, fontWeight = FontWeight.Bold, letterSpacing = 1.sp)
        }
        if (feedback.isNotBlank()) {
            Spacer(Modifier.height(8.dp))
            Text(feedback, color = if (valid) Color(0xFFFFC66D) else Color(0xFFFF9B8E), fontSize = 9.sp)
        }
        Spacer(Modifier.height(4.dp))
        Text("SECURITY NOTE • Account details are not sent or stored in this preview. Connect a secure authentication backend before enabling real sign-up.", color = Muted, fontSize = 8.sp)
    }
}

@Composable
private fun AutoUpdateScreen() {
    var checkRequested by remember { mutableStateOf(false) }
    var autoInstall by remember { mutableStateOf(false) }
    Column(Modifier.fillMaxSize().clip(RoundedCornerShape(10.dp))
        .background(Brush.linearGradient(listOf(Color(0xFF10243A), Panel)))
        .border(1.dp, Color(0xFF21445F), RoundedCornerShape(10.dp)).padding(18.dp)) {
        Text("UPDATE CENTRE", color = Cyan, fontSize = 13.sp, fontWeight = FontWeight.Bold, letterSpacing = 1.8.sp)
        Text("Manage GameMode versions and update preferences", color = Muted, fontSize = 9.sp)
        Spacer(Modifier.height(16.dp))
        Row(Modifier.fillMaxWidth().clip(RoundedCornerShape(8.dp)).background(Color(0xFF081626)).padding(14.dp), verticalAlignment = Alignment.CenterVertically) {
            Column(Modifier.weight(1f)) {
                Text("INSTALLED VERSION", color = Muted, fontSize = 8.sp)
                Text("GameMode • " + (contextVersionLabel()), color = White, fontSize = 15.sp, fontWeight = FontWeight.Bold)
                Text("Current build information", color = Muted, fontSize = 8.sp)
            }
            Text("LOCAL", color = Cyan, fontSize = 9.sp, fontWeight = FontWeight.Bold)
        }
        Spacer(Modifier.height(12.dp))
        Row(Modifier.fillMaxWidth().clip(RoundedCornerShape(8.dp)).background(Color(0xFF081626)).padding(14.dp), verticalAlignment = Alignment.CenterVertically) {
            Column(Modifier.weight(1f)) {
                Text("AUTOMATIC UPDATES", color = White, fontSize = 10.sp, fontWeight = FontWeight.Bold)
                Text("Allow GameMode to install verified releases automatically when the update service is connected.", color = Muted, fontSize = 8.sp)
            }
            androidx.compose.material3.Switch(checked = autoInstall, onCheckedChange = { autoInstall = it })
        }
        Spacer(Modifier.height(12.dp))
        Box(Modifier.fillMaxWidth().clip(RoundedCornerShape(7.dp)).background(Color(0xFF103A52)).border(1.dp, Cyan, RoundedCornerShape(7.dp)).clickable { checkRequested = true }.padding(13.dp), contentAlignment = Alignment.Center) {
            Text("CHECK FOR UPDATES", color = White, fontSize = 10.sp, fontWeight = FontWeight.Bold)
        }
        Spacer(Modifier.height(10.dp))
        Text(if (checkRequested) "Update service is not connected yet. No online version check was performed." else "Update feed: Not connected", color = Color(0xFFFFC66D), fontSize = 9.sp)
        Spacer(Modifier.height(12.dp))
        Text("UPDATE HISTORY", color = Cyan, fontSize = 9.sp, fontWeight = FontWeight.Bold, letterSpacing = 1.sp)
        Spacer(Modifier.height(6.dp))
        Text("No update installation history is available in this preview build.", color = Muted, fontSize = 9.sp)
        Spacer(Modifier.weight(1f))
        Text("Automatic download, signature verification and silent installation require the release service and Android package-install flow. This screen does not claim those functions are active.", color = Muted, fontSize = 8.sp)
    }
}

private fun contextVersionLabel(): String = "Preview"

@Composable
private fun GamesLibraryScreen() {
    val context = LocalContext.current
    val apps = remember { context.packageManager.queryIntentActivities(Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_LAUNCHER), 0).mapNotNull { r -> val p = r.activityInfo.packageName; if (p == context.packageName) null else p to (r.loadLabel(context.packageManager)?.toString() ?: p) }.distinctBy { it.first }.sortedBy { it.second.lowercase() } }
    var search by remember { mutableStateOf("") }
    var selectedPackage by remember { mutableStateOf<String?>(null) }
    var selectedProfile by remember(selectedPackage) { mutableStateOf(selectedPackage?.let { context.getSharedPreferences("game_profiles", 0).getString(it, "PERFORMANCE") } ?: "PERFORMANCE") }
    val visible = apps.filter { it.second.contains(search, true) || it.first.contains(search, true) }
    val selectedApp = apps.firstOrNull { it.first == selectedPackage }
    Column(Modifier.fillMaxSize().clip(RoundedCornerShape(10.dp)).background(Panel).border(1.dp, Color(0xFF21445F), RoundedCornerShape(10.dp)).padding(12.dp)) {
        Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
            Column {
                Text("GAME LIBRARY", color = Cyan, fontSize = 12.sp, fontWeight = FontWeight.Bold)
                Text(apps.size.toString() + " launchable apps • select one to configure", color = Muted, fontSize = 8.sp)
            }
            Spacer(Modifier.weight(1f))
            Text("APP PROFILES", color = Muted, fontSize = 8.sp)
        }
        Spacer(Modifier.height(7.dp))
        androidx.compose.material3.OutlinedTextField(value = search, onValueChange = { search = it }, modifier = Modifier.fillMaxWidth(), singleLine = true, placeholder = { Text("Search installed games and apps") })
        Spacer(Modifier.height(8.dp))
        Row(Modifier.weight(1f).fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            androidx.compose.foundation.lazy.LazyColumn(Modifier.weight(1.1f), verticalArrangement = Arrangement.spacedBy(5.dp)) {
                items(visible.size) { i ->
                    val app = visible[i]
                    val chosen = selectedPackage == app.first
                    Row(Modifier.fillMaxWidth().clip(RoundedCornerShape(6.dp))
                        .background(if (chosen) Color(0xFF123A54) else Color(0xFF10243A))
                        .border(1.dp, if (chosen) Cyan else Color(0xFF1D405B), RoundedCornerShape(6.dp))
                        .clickable { selectedPackage = app.first }.padding(9.dp),
                        verticalAlignment = Alignment.CenterVertically) {
                        Text(app.second, color = White, modifier = Modifier.weight(1f), fontSize = 10.sp, maxLines = 1)
                        Text(if (chosen) "SELECTED" else "›", color = if (chosen) Cyan else Muted, fontSize = 8.sp)
                    }
                }
            }
            Column(Modifier.weight(.9f).fillMaxHeight().clip(RoundedCornerShape(8.dp))
                .background(Color(0xFF081626)).border(1.dp, Color(0xFF1D405B), RoundedCornerShape(8.dp)).padding(12.dp),
                verticalArrangement = Arrangement.Center) {
                Text("GAME CONFIGURATION", color = Cyan, fontSize = 10.sp, fontWeight = FontWeight.Bold)
                Spacer(Modifier.height(8.dp))
                if (selectedApp == null) {
                    Text("Select an installed app from the list to configure its launch profile.", color = Muted, fontSize = 9.sp)
                } else {
                    Text(selectedApp.second, color = White, fontSize = 14.sp, fontWeight = FontWeight.Bold, maxLines = 2)
                    Text(selectedApp.first, color = Muted, fontSize = 7.sp, maxLines = 2)
                    Spacer(Modifier.height(12.dp))
                    Text("SESSION PROFILE", color = Muted, fontSize = 8.sp)
                    listOf("PERFORMANCE", "BALANCED", "BATTERY").forEach { profile ->
                        val chosen = selectedProfile == profile
                        Row(Modifier.fillMaxWidth().padding(top = 5.dp).clip(RoundedCornerShape(5.dp))
                            .background(if (chosen) Color(0xFF123A54) else Panel)
                            .border(1.dp, if (chosen) Cyan else Color(0xFF1D405B), RoundedCornerShape(5.dp))
                            .clickable { selectedProfile = profile; selectedPackage?.let { context.getSharedPreferences("game_profiles", 0).edit().putString(it, profile).apply() } }.padding(8.dp),
                            verticalAlignment = Alignment.CenterVertically) {
                            Text(profile, color = if (chosen) Cyan else Muted, fontSize = 8.sp, fontWeight = FontWeight.Bold)
                        }
                    }
                    Spacer(Modifier.height(10.dp))
                    Text("Profile is a saved in-app preference. Android performance tuning is not connected yet.", color = Color(0xFFFFC66D), fontSize = 8.sp)
                    Spacer(Modifier.height(10.dp))
                    Box(Modifier.fillMaxWidth().clip(RoundedCornerShape(6.dp))
                        .background(Color(0xFF103A52)).border(1.dp, Cyan, RoundedCornerShape(6.dp))
                        .clickable { context.packageManager.getLaunchIntentForPackage(selectedApp.first)?.let { context.startActivity(it) } }
                        .padding(vertical = 11.dp), contentAlignment = Alignment.Center) {
                        Text("LAUNCH SELECTED GAME  ›", color = White, fontSize = 9.sp, fontWeight = FontWeight.Bold)
                    }
                }
            }
        }
    }
}

@Composable
private fun InfoPanel(title: String, modifier: Modifier = Modifier, content: @Composable ColumnScope.() -> Unit) {
    Column(
        modifier.clip(RoundedCornerShape(10.dp))
            .background(Brush.linearGradient(listOf(Color(0xFF10243A), Panel)))
            .border(1.dp, Color(0xFF21445F), RoundedCornerShape(10.dp))
            .padding(12.dp)
    ) {
        Text(title, color = Cyan, fontSize = 9.sp, fontWeight = FontWeight.Bold, letterSpacing = 1.2.sp)
        Spacer(Modifier.height(12.dp))
        content(this)
    }
}

@Composable
private fun MetricLine(label: String, value: String, detail: String) {
    Column(Modifier.fillMaxWidth().padding(bottom = 13.dp)) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Text(label, color = Muted, fontSize = 8.sp, letterSpacing = .8.sp)
            Spacer(Modifier.weight(1f))
            Text(value, color = White, fontSize = 14.sp, fontWeight = FontWeight.Bold)
        }
        Text(detail, color = Color(0xFF59758E), fontSize = 8.sp)
    }
}

@Composable
private fun LogLine(time: String, message: String, good: Boolean) {
    Row(Modifier.fillMaxWidth().padding(bottom = 12.dp), verticalAlignment = Alignment.Top) {
        Text(time, color = Muted, fontSize = 8.sp)
        Spacer(Modifier.width(7.dp))
        Text("›", color = if (good) Cyan else Color(0xFFFFC66D), fontSize = 11.sp, fontWeight = FontWeight.Bold)
        Spacer(Modifier.width(5.dp))
        Text(message, color = Color(0xFFB7C9D9), fontSize = 8.sp, lineHeight = 12.sp)
    }
}

@Composable
private fun StatusChip(label: String, active: Boolean) {
    Row(
        Modifier.clip(CircleShape).background(if (active) Color(0xFF123D3D) else Color(0xFF17283A))
            .border(1.dp, if (active) Color(0xFF3DDCB8) else Color(0xFF31516B), CircleShape)
            .padding(horizontal = 10.dp, vertical = 6.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        Box(Modifier.size(6.dp).background(if (active) Color(0xFF3DDCB8) else Color(0xFF6E91AC), CircleShape))
        Spacer(Modifier.width(6.dp))
        Text(label, color = if (active) Color(0xFF8BF2D6) else Color(0xFFB4C9DB), fontSize = 8.sp, fontWeight = FontWeight.Bold, letterSpacing = 1.sp)
    }
}

@Composable
private fun CoreRings(active: Boolean) {
    val transition = rememberInfiniteTransition(label = "core-rings")
    val rotation by transition.animateFloat(
        initialValue = 0f,
        targetValue = 360f,
        animationSpec = infiniteRepeatable(tween(14000, easing = FastOutSlowInEasing), RepeatMode.Restart),
        label = "ring-rotation"
    )
    Canvas(Modifier.fillMaxSize()) {
        val center = Offset(size.width / 2f, size.height / 2f)
        val base = size.minDimension
        drawCircle(Cyan.copy(alpha = .05f), radius = base * .47f, center = center)
        drawCircle(Color(0xFF174A70).copy(alpha = .8f), radius = base * .43f, center = center, style = Stroke(width = 1.5.dp.toPx()))
        drawCircle(Cyan.copy(alpha = .55f), radius = base * .35f, center = center, style = Stroke(width = 1.dp.toPx()))
        drawArc(
            brush = Brush.sweepGradient(listOf(Cyan, Blue, Color.Transparent, Cyan)),
            startAngle = rotation,
            sweepAngle = 235f,
            useCenter = false,
            topLeft = Offset(center.x - base * .43f, center.y - base * .43f),
            size = androidx.compose.ui.geometry.Size(base * .86f, base * .86f),
            style = Stroke(width = 3.dp.toPx(), cap = StrokeCap.Round)
        )
        drawArc(
            color = if (active) Color(0xFF43E9C5) else Blue.copy(alpha = .8f),
            startAngle = 200f,
            sweepAngle = 125f,
            useCenter = false,
            topLeft = Offset(center.x - base * .34f, center.y - base * .34f),
            size = androidx.compose.ui.geometry.Size(base * .68f, base * .68f),
            style = Stroke(width = 2.dp.toPx(), cap = StrokeCap.Round)
        )
        for (i in 0 until 24) {
            val angle = Math.toRadians((i * 15.0) + rotation * .15)
            val inner = base * .455f
            val outer = if (i % 3 == 0) base * .49f else base * .475f
            val x1 = center.x + kotlin.math.cos(angle).toFloat() * inner
            val y1 = center.y + kotlin.math.sin(angle).toFloat() * inner
            val x2 = center.x + kotlin.math.cos(angle).toFloat() * outer
            val y2 = center.y + kotlin.math.sin(angle).toFloat() * outer
            drawLine(Cyan.copy(alpha = if (i % 3 == 0) .85f else .32f), Offset(x1, y1), Offset(x2, y2), strokeWidth = if (i % 3 == 0) 2.dp.toPx() else 1.dp.toPx())
        }
    }
}
''', encoding="utf-8")
print(f"Patched {target}")

# Expose launcher activities to the Games Library on Android 11+.
for manifest in Path("source/gamemode").rglob("AndroidManifest.xml"):
    xml = manifest.read_text()
    if "<queries>" not in xml and "<application" in xml:
        xml = xml.replace(
            "<application",
            '<queries><intent><action android:name="android.intent.action.MAIN" /><category android:name="android.intent.category.LAUNCHER" /></intent></queries>\\n    <application',
            1
        )
        manifest.write_text(xml)



# First functional layer: read the Android battery level and record timed sessions locally.
# These are supported app-level features; they do not claim CPU/GPU tuning.
activity = target.read_text(encoding="utf-8")
activity = activity.replace(
    "import android.content.Intent\n",
    "import android.content.Intent\nimport android.content.IntentFilter\nimport android.os.SystemClock\n"
)
activity = activity.replace(
    "import androidx.compose.runtime.Composable\n",
    "import androidx.compose.runtime.Composable\nimport androidx.compose.runtime.LaunchedEffect\n"
)
activity = activity.replace(
    "import androidx.compose.runtime.setValue\n",
    "import androidx.compose.runtime.setValue\nimport kotlinx.coroutines.delay\n"
)
activity = activity.replace(
    "private fun GameModeHomeScreen() {\n    var active by remember { mutableStateOf(false) }",
    """private fun GameModeHomeScreen() {
    val context = LocalContext.current
    var batteryPercent by remember { mutableStateOf(readBatteryPercent(context)) }
    var active by remember { mutableStateOf(false) }
    var sessionStartMillis by remember { mutableStateOf(0L) }
    var elapsedSeconds by remember { mutableStateOf(0L) }
    LaunchedEffect(Unit) {
        while (true) {
            batteryPercent = readBatteryPercent(context)
            delay(30_000)
        }
    }
    LaunchedEffect(active, sessionStartMillis) {
        while (active) {
            elapsedSeconds = ((SystemClock.elapsedRealtime() - sessionStartMillis) / 1000L).coerceAtLeast(0L)
            delay(1000)
        }
    }"""
)
activity = activity.replace(
    '                "SETTINGS" -> AutoUpdateScreen()',
    '                "SETTINGS" -> AutoUpdateScreen()\n                "HISTORY" -> SessionHistoryScreen()'
)
activity = activity.replace(
    '                    MetricLine("BATTERY", "—", "Live reading unavailable")',
    '                    MetricLine("BATTERY", batteryPercent?.let { "$it%" } ?: "—", "Android battery broadcast")'
)
activity = activity.replace(
    '                    .clickable { active = !active }',
    """                    .clickable {
                        if (!active) {
                            sessionStartMillis = SystemClock.elapsedRealtime()
                            elapsedSeconds = 0L
                            active = true
                        } else {
                            val duration = ((SystemClock.elapsedRealtime() - sessionStartMillis) / 1000L).coerceAtLeast(0L)
                            val prefs = context.getSharedPreferences("game_sessions", 0)
                            val previous = prefs.getString("history", "") ?: ""
                            val entry = "Session • \${duration}s • \${System.currentTimeMillis()}"
                            prefs.edit().putString("history", (listOf(entry) + previous.split("\\\\n").filter { it.isNotBlank() }).take(30).joinToString("\\\\n")).apply()
                            elapsedSeconds = duration
                            active = false
                        }
                    }"""
)
activity = activity.replace(
    '                    Text("SELECT PERFORMANCE PROFILE", color = Muted, fontSize = 8.sp, letterSpacing = 1.2.sp)',
    """                    Text(
                        if (active) "SESSION TIME  •  \${formatSessionDuration(elapsedSeconds)}" else "SESSION TIMER READY",
                        color = if (active) Cyan else Muted, fontSize = 9.sp, fontWeight = FontWeight.Bold
                    )
                    Spacer(Modifier.height(5.dp))
                    Text("SELECT PERFORMANCE PROFILE", color = Muted, fontSize = 8.sp, letterSpacing = 1.2.sp)"""
)
activity = activity.replace(
    '"UI PREVIEW BUILD  •  METRICS ARE NOT YET CONNECTED TO ANDROID SERVICES"',
    '"BATTERY + LOCAL SESSION TIMER CONNECTED  •  CPU/GPU TUNING NOT AVAILABLE"'
)
target.write_text(activity, encoding="utf-8")

with target.open("a", encoding="utf-8") as out:
    out.write(r"""

private fun readBatteryPercent(context: android.content.Context): Int? {
    val intent = context.registerReceiver(null, IntentFilter(Intent.ACTION_BATTERY_CHANGED)) ?: return null
    val level = intent.getIntExtra(android.os.BatteryManager.EXTRA_LEVEL, -1)
    val scale = intent.getIntExtra(android.os.BatteryManager.EXTRA_SCALE, -1)
    if (level < 0 || scale <= 0) return null
    return ((level * 100f) / scale).toInt().coerceIn(0, 100)
}

private fun formatSessionDuration(seconds: Long): String {
    val hours = seconds / 3600
    val minutes = (seconds % 3600) / 60
    val remaining = seconds % 60
    return "%02d:%02d:%02d".format(hours, minutes, remaining)
}

@Composable
private fun SessionHistoryScreen() {
    val context = LocalContext.current
    val entries = remember {
        context.getSharedPreferences("game_sessions", 0)
            .getString("history", "")?.lines()?.filter { it.isNotBlank() } ?: emptyList()
    }
    Column(
        Modifier.fillMaxSize().clip(RoundedCornerShape(10.dp))
            .background(Brush.linearGradient(listOf(Color(0xFF10243A), Panel)))
            .border(1.dp, Color(0xFF21445F), RoundedCornerShape(10.dp))
            .padding(18.dp)
    ) {
        Text("SESSION HISTORY", color = Cyan, fontSize = 13.sp, fontWeight = FontWeight.Bold, letterSpacing = 1.8.sp)
        Text("Locally saved GameMode session timer records", color = Muted, fontSize = 9.sp)
        Spacer(Modifier.height(14.dp))
        if (entries.isEmpty()) {
            Text("No completed sessions yet. Start and stop a session from Home to create your first record.", color = Muted, fontSize = 10.sp)
        } else {
            entries.take(20).forEachIndexed { index, entry ->
                Row(
                    Modifier.fillMaxWidth().padding(vertical = 5.dp)
                        .clip(RoundedCornerShape(6.dp)).background(Color(0xFF081626)).padding(10.dp),
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    Text("#\${index + 1}", color = Cyan, fontSize = 9.sp, fontWeight = FontWeight.Bold)
                    Spacer(Modifier.width(10.dp))
                    Text(entry, color = White, fontSize = 9.sp)
                }
            }
        }
        Spacer(Modifier.weight(1f))
        Text("Session duration is measured while GameMode is running. It does not yet detect when a selected game exits.", color = Muted, fontSize = 8.sp)
    }
}
""")
print("Added battery telemetry and local session history.")

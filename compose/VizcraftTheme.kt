// Vizcraft Theme - generated from tokens.json by build.py, do not edit by hand. Copyright 2026 Vizcraft.pl Jacek Jabłonowski. SPDX-License-Identifier: Apache-2.0
// Jetpack Compose (Material 3). Copy into your app, change the package, wrap your UI in VizcraftTheme { }.
package pl.vizcraft.theme

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.ColorScheme
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Shapes
import androidx.compose.material3.Text
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

/** The colours a component needs, the same names in both themes. */
data class Colors(
    val bg: Color, val surface: Color, val surfaceHi: Color, val surfaceTop: Color, val border: Color,
    val text: Color, val muted: Color, val faint: Color, val magenta: Color, val magentaText: Color,
    val onAccent: Color, val focus: Color,
)

interface VizcraftPalette {
    val data: List<Color>
    val sequential: List<Color>
    val brand: Brush
    val button: Brush
    val highlight: Brush
    val colors: Colors
    val scheme: ColorScheme
}

/** Vizcraft dark palette. */
object VizcraftDark : VizcraftPalette {
    val Bg = Color(0xFF0D1117)
    val Surface = Color(0xFF161B22)
    val SurfaceHi = Color(0xFF1C2128)
    val SurfaceTop = Color(0xFF262C36)
    val Border = Color(0xFF30363D)
    val ControlBorder = Color(0xFF828B95)
    val Text = Color(0xFFE6EDF3)
    val Muted = Color(0xFF8B949E)
    val Faint = Color(0xFF828B95)
    val Magenta = Color(0xFFAD1457)
    val MagentaText = Color(0xFFF0479F)
    val MagentaBright = Color(0xFFE91E8C)
    val MagentaButton = Color(0xFFC2185B)
    val MagentaDeep = Color(0xFF880E4F)
    val Cyan = Color(0xFF00BCD4)
    val Green = Color(0xFF3FB950)
    val Amber = Color(0xFFD29922)
    val Focus = Color(0xFF00BCD4)
    val Positive = Color(0xFF3FB950)
    val Negative = Color(0xFFFF7B72)
    val OnAccent = Color(0xFFFFFFFF)

    override val data = listOf(Color(0xFFE91E8C), Color(0xFF00A5BB), Color(0xFFC78B18), Color(0xFF4CAF7A), Color(0xFF8B949E))
    override val sequential = listOf(Color(0xFF8A2F60), Color(0xFFB12F74), Color(0xFFD6408A), Color(0xFFEF72AD), Color(0xFFFBB6D5))
    override val brand = Brush.horizontalGradient(listOf(MagentaBright, Cyan))
    override val button = Brush.linearGradient(listOf(MagentaButton, Magenta, MagentaDeep))
    override val highlight = Brush.linearGradient(listOf(MagentaBright, Cyan, Amber))
    override val colors = Colors(Bg, Surface, SurfaceHi, SurfaceTop, Border, Text, Muted, Faint, Magenta, MagentaText, OnAccent, Focus)

    override val scheme = darkColorScheme(
        primary = Magenta, onPrimary = OnAccent,
        primaryContainer = SurfaceTop, onPrimaryContainer = Text,
        secondary = Cyan, onSecondary = Bg,
        tertiary = Amber, onTertiary = Bg,
        background = Bg, onBackground = Text,
        surface = Surface, onSurface = Text,
        surfaceVariant = SurfaceHi, onSurfaceVariant = Muted,
        surfaceContainerLowest = Bg, surfaceContainerLow = Surface, surfaceContainer = SurfaceHi,
        surfaceContainerHigh = SurfaceHi, surfaceContainerHighest = SurfaceTop,
        outline = ControlBorder, outlineVariant = Border,
        error = Negative, onError = OnAccent,
    )
}

/** Vizcraft light palette. */
object VizcraftLight : VizcraftPalette {
    val Bg = Color(0xFFF6F8FA)
    val Surface = Color(0xFFFFFFFF)
    val SurfaceHi = Color(0xFFF6F8FA)
    val SurfaceTop = Color(0xFFEAEEF2)
    val Border = Color(0xFFD0D7DE)
    val ControlBorder = Color(0xFF656D76)
    val Text = Color(0xFF1F2328)
    val Muted = Color(0xFF59636E)
    val Faint = Color(0xFF656D76)
    val Magenta = Color(0xFFAD1457)
    val MagentaText = Color(0xFFAD1457)
    val MagentaBright = Color(0xFFC2185B)
    val MagentaButton = Color(0xFFC2185B)
    val MagentaDeep = Color(0xFF880E4F)
    val Cyan = Color(0xFF007A87)
    val Green = Color(0xFF1A7F37)
    val Amber = Color(0xFF9A6700)
    val Focus = Color(0xFF007A87)
    val Positive = Color(0xFF1A7F37)
    val Negative = Color(0xFFCF222E)
    val OnAccent = Color(0xFFFFFFFF)

    override val data = listOf(Color(0xFFC2185B), Color(0xFF0090A0), Color(0xFFA86F00), Color(0xFF2E9A5E), Color(0xFF8C959F))
    override val sequential = listOf(Color(0xFFEE8DBA), Color(0xFFE05A98), Color(0xFFC2185B), Color(0xFF96114A), Color(0xFF6A0B34))
    override val brand = Brush.horizontalGradient(listOf(MagentaBright, Cyan))
    override val button = Brush.linearGradient(listOf(MagentaButton, Magenta, MagentaDeep))
    override val highlight = Brush.linearGradient(listOf(MagentaBright, Cyan, Amber))
    override val colors = Colors(Bg, Surface, SurfaceHi, SurfaceTop, Border, Text, Muted, Faint, Magenta, MagentaText, OnAccent, Focus)

    override val scheme = lightColorScheme(
        primary = Magenta, onPrimary = OnAccent,
        primaryContainer = SurfaceTop, onPrimaryContainer = Text,
        secondary = Cyan, onSecondary = Bg,
        tertiary = Amber, onTertiary = Bg,
        background = Bg, onBackground = Text,
        surface = Surface, onSurface = Text,
        surfaceVariant = SurfaceHi, onSurfaceVariant = Muted,
        surfaceContainerLowest = Bg, surfaceContainerLow = Surface, surfaceContainer = SurfaceHi,
        surfaceContainerHigh = SurfaceHi, surfaceContainerHighest = SurfaceTop,
        outline = ControlBorder, outlineVariant = Border,
        error = Negative, onError = OnAccent,
    )
}

object VizcraftShape {
    val Sm: Dp = 6.dp
    val Control: Dp = 10.dp
    val Card: Dp = 12.dp
    val Panel: Dp = 24.dp
}

val LocalVizcraft = staticCompositionLocalOf<VizcraftPalette> { VizcraftDark }

/** Dark by default, like the site; pass darkTheme = isSystemInDarkTheme() to follow the system. */
@Composable
fun VizcraftTheme(darkTheme: Boolean = true, content: @Composable () -> Unit) {
    val p = if (darkTheme) VizcraftDark else VizcraftLight
    val shapes = Shapes(
        extraSmall = RoundedCornerShape(VizcraftShape.Control), small = RoundedCornerShape(VizcraftShape.Control),
        medium = RoundedCornerShape(VizcraftShape.Card), large = RoundedCornerShape(VizcraftShape.Panel),
    )
    CompositionLocalProvider(LocalVizcraft provides p) {
        MaterialTheme(colorScheme = p.scheme, shapes = shapes, content = content)
    }
}

/** Primary action: magenta gradient, rounded rectangle, soft glow. */
@Composable
fun PrimaryButton(text: String, enabled: Boolean = true, modifier: Modifier = Modifier, onClick: () -> Unit) {
    val p = LocalVizcraft.current
    val shape = RoundedCornerShape(VizcraftShape.Control)
    Box(modifier
        .alpha(if (enabled) 1f else 0.4f)
        .shadow(if (enabled) 10.dp else 0.dp, shape, ambientColor = p.colors.magenta, spotColor = p.colors.magenta)
        .clip(shape).background(p.button)
        .clickable(enabled = enabled, onClick = onClick)
        .heightIn(min = 44.dp)
        .padding(horizontal = 20.dp, vertical = 12.dp), contentAlignment = Alignment.Center) {
        Text(text, color = p.colors.onAccent, fontWeight = FontWeight.SemiBold, fontSize = 14.sp)
    }
}

/** Secondary action: magenta outline and label, no fill. */
@Composable
fun SecondaryButton(text: String, enabled: Boolean = true, modifier: Modifier = Modifier, onClick: () -> Unit) {
    val p = LocalVizcraft.current
    val shape = RoundedCornerShape(VizcraftShape.Control)
    Box(modifier
        .alpha(if (enabled) 1f else 0.4f)
        .clip(shape).border(1.5.dp, p.colors.magentaText, shape)
        .clickable(enabled = enabled, onClick = onClick)
        .heightIn(min = 44.dp)
        .padding(horizontal = 20.dp, vertical = 12.dp), contentAlignment = Alignment.Center) {
        Text(text, color = p.colors.magentaText, fontWeight = FontWeight.SemiBold, fontSize = 14.sp)
    }
}

/** A card; active = gradient outline (the site's highlight, without the rotation). */
@Composable
fun VizcraftCard(active: Boolean = false, modifier: Modifier = Modifier, content: @Composable () -> Unit) {
    val p = LocalVizcraft.current
    val shape = RoundedCornerShape(VizcraftShape.Card)
    Box(modifier
        .clip(shape)
        .background(p.colors.surfaceHi)
        .then(if (active) Modifier.border(1.5.dp, p.highlight, shape) else Modifier.border(1.dp, p.colors.border, shape))
        .padding(16.dp)) { content() }
}

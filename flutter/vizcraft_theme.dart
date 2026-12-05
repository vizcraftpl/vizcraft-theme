// Vizcraft Theme - generated from tokens.json by build.py, do not edit by hand. Copyright 2026 Vizcraft.pl Jacek Jabłonowski. SPDX-License-Identifier: Apache-2.0
// Flutter (Material 3):  MaterialApp(theme: vizcraftLightTheme(), darkTheme: vizcraftDarkTheme(), themeMode: ThemeMode.dark, ...)
import 'package:flutter/material.dart';

/// Vizcraft dark palette.
class VizcraftDark {
  VizcraftDark._();
  static const bg = Color(0xFF0D1117);
  static const surface = Color(0xFF161B22);
  static const surfaceHi = Color(0xFF1C2128);
  static const surfaceTop = Color(0xFF262C36);
  static const border = Color(0xFF30363D);
  static const controlBorder = Color(0xFF828B95);
  static const text = Color(0xFFE6EDF3);
  static const muted = Color(0xFF8B949E);
  static const faint = Color(0xFF828B95);
  static const magenta = Color(0xFFAD1457);
  static const magentaText = Color(0xFFF0479F);
  static const magentaBright = Color(0xFFE91E8C);
  static const magentaButton = Color(0xFFC2185B);
  static const magentaDeep = Color(0xFF880E4F);
  static const cyan = Color(0xFF00BCD4);
  static const green = Color(0xFF3FB950);
  static const amber = Color(0xFFD29922);
  static const focus = Color(0xFF00BCD4);
  static const positive = Color(0xFF3FB950);
  static const negative = Color(0xFFFF7B72);
  static const onAccent = Color(0xFFFFFFFF);

  /// Chart series in fixed order; the last is Other.
  static const data = <Color>[Color(0xFFE91E8C), Color(0xFF00A5BB), Color(0xFFC78B18), Color(0xFF4CAF7A), Color(0xFF8B949E)];
  /// Magenta ramp for heatmaps, low to high.
  static const sequential = <Color>[Color(0xFF8A2F60), Color(0xFFB12F74), Color(0xFFD6408A), Color(0xFFEF72AD), Color(0xFFFBB6D5)];
  static const brand = LinearGradient(colors: [magentaBright, cyan]);
  static const button = LinearGradient(begin: Alignment.topLeft, end: Alignment.bottomRight, colors: [magentaButton, magenta, magentaDeep]);
}

/// Vizcraft light palette.
class VizcraftLight {
  VizcraftLight._();
  static const bg = Color(0xFFF6F8FA);
  static const surface = Color(0xFFFFFFFF);
  static const surfaceHi = Color(0xFFF6F8FA);
  static const surfaceTop = Color(0xFFEAEEF2);
  static const border = Color(0xFFD0D7DE);
  static const controlBorder = Color(0xFF656D76);
  static const text = Color(0xFF1F2328);
  static const muted = Color(0xFF59636E);
  static const faint = Color(0xFF656D76);
  static const magenta = Color(0xFFAD1457);
  static const magentaText = Color(0xFFF0479F);
  static const magentaBright = Color(0xFFE91E8C);
  static const magentaButton = Color(0xFFE91E8C);
  static const magentaDeep = Color(0xFF880E4F);
  static const cyan = Color(0xFF00BCD4);
  static const green = Color(0xFF3FB950);
  static const amber = Color(0xFFD29922);
  static const focus = Color(0xFF007A87);
  static const positive = Color(0xFF1A7F37);
  static const negative = Color(0xFFCF222E);
  static const onAccent = Color(0xFFFFFFFF);

  /// Chart series in fixed order; the last is Other.
  static const data = <Color>[Color(0xFFE91E8C), Color(0xFF00A5BB), Color(0xFFC78B18), Color(0xFF4CAF7A), Color(0xFF8C959F)];
  /// Magenta ramp for heatmaps, low to high.
  static const sequential = <Color>[Color(0xFFEE8DBA), Color(0xFFE05A98), Color(0xFFC2185B), Color(0xFF96114A), Color(0xFF6A0B34)];
  static const brand = LinearGradient(colors: [magentaBright, cyan]);
  static const button = LinearGradient(begin: Alignment.topLeft, end: Alignment.bottomRight, colors: [magentaButton, magenta, magentaDeep]);
}

class VizcraftRadius {
  VizcraftRadius._();
  static const sm = 6.0;
  static const control = 10.0;
  static const card = 12.0;
  static const panel = 24.0;
}

ThemeData vizcraftDarkTheme() {
  final control = RoundedRectangleBorder(borderRadius: BorderRadius.circular(VizcraftRadius.control));
  const scheme = ColorScheme(
    brightness: Brightness.dark,
    primary: VizcraftDark.magenta, onPrimary: VizcraftDark.onAccent,
    primaryContainer: VizcraftDark.surfaceTop, onPrimaryContainer: VizcraftDark.text,
    secondary: VizcraftDark.cyan, onSecondary: VizcraftDark.bg,
    tertiary: VizcraftDark.amber, onTertiary: VizcraftDark.bg,
    error: VizcraftDark.negative, onError: VizcraftDark.onAccent,
    surface: VizcraftDark.surface, onSurface: VizcraftDark.text, onSurfaceVariant: VizcraftDark.muted,
    surfaceContainerLowest: VizcraftDark.bg, surfaceContainerLow: VizcraftDark.surface,
    surfaceContainer: VizcraftDark.surfaceHi, surfaceContainerHigh: VizcraftDark.surfaceHi,
    surfaceContainerHighest: VizcraftDark.surfaceTop,
    outline: VizcraftDark.controlBorder, outlineVariant: VizcraftDark.border,
  );
  return ThemeData(
    useMaterial3: true,
    colorScheme: scheme,
    scaffoldBackgroundColor: VizcraftDark.bg,
    fontFamily: 'Inter',
    cardTheme: CardThemeData(
      color: VizcraftDark.surfaceHi,
      elevation: 0,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(VizcraftRadius.card),
        side: const BorderSide(color: VizcraftDark.border),
      ),
    ),
    filledButtonTheme: FilledButtonThemeData(style: FilledButton.styleFrom(
      backgroundColor: VizcraftDark.magenta, foregroundColor: VizcraftDark.onAccent, shape: control, minimumSize: const Size(0, 44),
      textStyle: const TextStyle(fontWeight: FontWeight.w600),
    )),
    outlinedButtonTheme: OutlinedButtonThemeData(style: OutlinedButton.styleFrom(
      foregroundColor: VizcraftDark.magentaText, side: const BorderSide(color: VizcraftDark.magentaText, width: 1.5), shape: control,
      minimumSize: const Size(0, 44),
    )),
    textButtonTheme: TextButtonThemeData(style: TextButton.styleFrom(foregroundColor: VizcraftDark.magentaText)),
    inputDecorationTheme: InputDecorationTheme(
      filled: true, fillColor: VizcraftDark.surfaceHi,
      hintStyle: const TextStyle(color: VizcraftDark.faint),
      border: OutlineInputBorder(borderRadius: BorderRadius.circular(VizcraftRadius.control),
          borderSide: const BorderSide(color: VizcraftDark.controlBorder)),
      enabledBorder: OutlineInputBorder(borderRadius: BorderRadius.circular(VizcraftRadius.control),
          borderSide: const BorderSide(color: VizcraftDark.controlBorder)),
      focusedBorder: OutlineInputBorder(borderRadius: BorderRadius.circular(VizcraftRadius.control),
          borderSide: const BorderSide(color: VizcraftDark.focus, width: 2)),
      errorBorder: OutlineInputBorder(borderRadius: BorderRadius.circular(VizcraftRadius.control),
          borderSide: const BorderSide(color: VizcraftDark.negative)),
    ),
    dividerColor: VizcraftDark.border,
    sliderTheme: const SliderThemeData(activeTrackColor: VizcraftDark.magenta, thumbColor: VizcraftDark.magenta,
        inactiveTrackColor: VizcraftDark.border),
    progressIndicatorTheme: const ProgressIndicatorThemeData(color: VizcraftDark.magentaBright, linearTrackColor: VizcraftDark.surfaceHi),
    chipTheme: const ChipThemeData(backgroundColor: VizcraftDark.surfaceHi, labelStyle: TextStyle(color: VizcraftDark.muted),
        shape: StadiumBorder(side: BorderSide(color: VizcraftDark.border))),
    tooltipTheme: TooltipThemeData(decoration: BoxDecoration(color: VizcraftDark.surface,
        border: Border.all(color: VizcraftDark.border), borderRadius: BorderRadius.circular(VizcraftRadius.control)),
        textStyle: const TextStyle(color: VizcraftDark.text)),
  );
}

ThemeData vizcraftLightTheme() {
  final control = RoundedRectangleBorder(borderRadius: BorderRadius.circular(VizcraftRadius.control));
  const scheme = ColorScheme(
    brightness: Brightness.light,
    primary: VizcraftLight.magenta, onPrimary: VizcraftLight.onAccent,
    primaryContainer: VizcraftLight.surfaceTop, onPrimaryContainer: VizcraftLight.text,
    secondary: VizcraftLight.cyan, onSecondary: VizcraftLight.bg,
    tertiary: VizcraftLight.amber, onTertiary: VizcraftLight.bg,
    error: VizcraftLight.negative, onError: VizcraftLight.onAccent,
    surface: VizcraftLight.surface, onSurface: VizcraftLight.text, onSurfaceVariant: VizcraftLight.muted,
    surfaceContainerLowest: VizcraftLight.bg, surfaceContainerLow: VizcraftLight.surface,
    surfaceContainer: VizcraftLight.surfaceHi, surfaceContainerHigh: VizcraftLight.surfaceHi,
    surfaceContainerHighest: VizcraftLight.surfaceTop,
    outline: VizcraftLight.controlBorder, outlineVariant: VizcraftLight.border,
  );
  return ThemeData(
    useMaterial3: true,
    colorScheme: scheme,
    scaffoldBackgroundColor: VizcraftLight.bg,
    fontFamily: 'Inter',
    cardTheme: CardThemeData(
      color: VizcraftLight.surfaceHi,
      elevation: 0,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(VizcraftRadius.card),
        side: const BorderSide(color: VizcraftLight.border),
      ),
    ),
    filledButtonTheme: FilledButtonThemeData(style: FilledButton.styleFrom(
      backgroundColor: VizcraftLight.magenta, foregroundColor: VizcraftLight.onAccent, shape: control, minimumSize: const Size(0, 44),
      textStyle: const TextStyle(fontWeight: FontWeight.w600),
    )),
    outlinedButtonTheme: OutlinedButtonThemeData(style: OutlinedButton.styleFrom(
      foregroundColor: VizcraftLight.magentaText, side: const BorderSide(color: VizcraftLight.magentaText, width: 1.5), shape: control,
      minimumSize: const Size(0, 44),
    )),
    textButtonTheme: TextButtonThemeData(style: TextButton.styleFrom(foregroundColor: VizcraftLight.magentaText)),
    inputDecorationTheme: InputDecorationTheme(
      filled: true, fillColor: VizcraftLight.surfaceHi,
      hintStyle: const TextStyle(color: VizcraftLight.faint),
      border: OutlineInputBorder(borderRadius: BorderRadius.circular(VizcraftRadius.control),
          borderSide: const BorderSide(color: VizcraftLight.controlBorder)),
      enabledBorder: OutlineInputBorder(borderRadius: BorderRadius.circular(VizcraftRadius.control),
          borderSide: const BorderSide(color: VizcraftLight.controlBorder)),
      focusedBorder: OutlineInputBorder(borderRadius: BorderRadius.circular(VizcraftRadius.control),
          borderSide: const BorderSide(color: VizcraftLight.focus, width: 2)),
      errorBorder: OutlineInputBorder(borderRadius: BorderRadius.circular(VizcraftRadius.control),
          borderSide: const BorderSide(color: VizcraftLight.negative)),
    ),
    dividerColor: VizcraftLight.border,
    sliderTheme: const SliderThemeData(activeTrackColor: VizcraftLight.magenta, thumbColor: VizcraftLight.magenta,
        inactiveTrackColor: VizcraftLight.border),
    progressIndicatorTheme: const ProgressIndicatorThemeData(color: VizcraftLight.magentaBright, linearTrackColor: VizcraftLight.surfaceHi),
    chipTheme: const ChipThemeData(backgroundColor: VizcraftLight.surfaceHi, labelStyle: TextStyle(color: VizcraftLight.muted),
        shape: StadiumBorder(side: BorderSide(color: VizcraftLight.border))),
    tooltipTheme: TooltipThemeData(decoration: BoxDecoration(color: VizcraftLight.surface,
        border: Border.all(color: VizcraftLight.border), borderRadius: BorderRadius.circular(VizcraftRadius.control)),
        textStyle: const TextStyle(color: VizcraftLight.text)),
  );
}

/// Primary action: magenta gradient, rounded rectangle, soft glow. Pass the theme's gradient and glow colour.
class PrimaryButton extends StatelessWidget {
  const PrimaryButton({super.key, required this.label, this.onPressed, this.dark = true});
  final String label;
  final VoidCallback? onPressed;
  final bool dark;

  @override
  Widget build(BuildContext context) {
    final enabled = onPressed != null;
    final glow = dark ? VizcraftDark.magentaBright : VizcraftLight.magentaBright;
    return Opacity(
      opacity: enabled ? 1 : 0.4,
      child: DecoratedBox(
        decoration: BoxDecoration(
          gradient: dark ? VizcraftDark.button : VizcraftLight.button,
          borderRadius: BorderRadius.circular(VizcraftRadius.control),
          boxShadow: enabled ? [BoxShadow(color: glow.withValues(alpha: 0.45), blurRadius: 18)] : null,
        ),
        child: Material(
          type: MaterialType.transparency,
          child: InkWell(
            borderRadius: BorderRadius.circular(VizcraftRadius.control),
            onTap: onPressed,
            child: ConstrainedBox(
              constraints: const BoxConstraints(minHeight: 44),
              child: Padding(
                padding: const EdgeInsets.symmetric(horizontal: 20, vertical: 12),
                child: Text(label, style: const TextStyle(color: Colors.white, fontWeight: FontWeight.w600)),
              ),
            ),
          ),
        ),
      ),
    );
  }
}

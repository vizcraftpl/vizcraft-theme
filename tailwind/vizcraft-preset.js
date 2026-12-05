// Vizcraft Theme - generated from tokens.json by build.py, do not edit by hand. Copyright 2026 Vizcraft.pl Jacek Jabłonowski. SPDX-License-Identifier: Apache-2.0
// Tailwind CSS v3:  module.exports = { presets: [require('./vizcraft-preset.js')], ... }
// Colours are CSS variables, so they follow data-theme="dark" / "light": also load tailwind/vizcraft-vars.css. Classes: bg-vz-bg, text-vz-magenta-text, border-vz-border,
// rounded-vz-card, bg-vz-brand, shadow-vz-glow, font-vz ...
module.exports = {
  theme: {
    extend: {
      colors: {
        vz: {
          'bg': 'var(--vz-tw-bg)',
          'surface': 'var(--vz-tw-surface)',
          'surface-hi': 'var(--vz-tw-surface-hi)',
          'surface-top': 'var(--vz-tw-surface-top)',
          'border': 'var(--vz-tw-border)',
          'control-border': 'var(--vz-tw-control-border)',
          'text': 'var(--vz-tw-text)',
          'muted': 'var(--vz-tw-muted)',
          'faint': 'var(--vz-tw-faint)',
          'magenta': 'var(--vz-tw-magenta)',
          'magenta-text': 'var(--vz-tw-magenta-text)',
          'magenta-bright': 'var(--vz-tw-magenta-bright)',
          'magenta-button': 'var(--vz-tw-magenta-button)',
          'magenta-deep': 'var(--vz-tw-magenta-deep)',
          'cyan': 'var(--vz-tw-cyan)',
          'green': 'var(--vz-tw-green)',
          'amber': 'var(--vz-tw-amber)',
          'focus': 'var(--vz-tw-focus)',
          'positive': 'var(--vz-tw-positive)',
          'negative': 'var(--vz-tw-negative)',
          'on-accent': 'var(--vz-tw-on-accent)',
          'data-1': 'var(--vz-data-1)',
          'data-2': 'var(--vz-data-2)',
          'data-3': 'var(--vz-data-3)',
          'data-4': 'var(--vz-data-4)',
          'data-5': 'var(--vz-data-5)'
        }
      },
      borderRadius: {
        'vz-sm': '6px',
        'vz-control': '10px',
        'vz-card': '12px',
        'vz-panel': '24px',
        'vz-pill': '999px'
      },
      backgroundImage: {
        'vz-brand': 'linear-gradient(90deg, var(--vz-tw-magenta-bright), var(--vz-tw-cyan))',
        'vz-button': 'linear-gradient(135deg, var(--vz-tw-magenta-button), var(--vz-tw-magenta) 55%, var(--vz-tw-magenta-deep))'
      },
      boxShadow: {
        'vz-glow': '0 0 18px -2px var(--vz-tw-magenta-bright)'
      },
      fontFamily: {
        vz: ['Inter', 'Segoe UI', 'system-ui', '-apple-system', 'sans-serif'],
        'vz-display': ['Space Grotesk', 'Segoe UI', 'system-ui', 'sans-serif'],
        'vz-mono': ['ui-monospace', 'Cascadia Mono', 'Consolas', 'Menlo', 'monospace']
      }
    }
  }
};

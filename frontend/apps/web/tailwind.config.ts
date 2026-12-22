import type { Config } from 'tailwindcss';

// 色值全部映射自 packages/tokens/tokens.css（UI 规范 6.8），禁止在此硬编码色值
const config: Config = {
  content: ['./index.html', './src/**/*.{ts,tsx}'],
  theme: {
    extend: {
      colors: {
        wood: {
          900: 'var(--wood-900)',
          800: 'var(--wood-800)',
          700: 'var(--wood-700)',
        },
        cream: {
          50: 'var(--cream-50)',
          100: 'var(--cream-100)',
          200: 'var(--cream-200)',
        },
        gold: {
          DEFAULT: 'var(--gold)',
          light: 'var(--gold-light)',
          text: 'var(--gold-text)',
        },
        ink: {
          DEFAULT: 'var(--ink)',
          light: 'var(--ink-light)',
          muted: 'var(--ink-muted)',
        },
      },
      fontFamily: {
        serif: ['var(--font-serif)'],
        sans: ['var(--font-sans)'],
        en: ['var(--font-en)'],
      },
    },
  },
  plugins: [],
};

export default config;

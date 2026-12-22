import react from '@vitejs/plugin-react';
import { defineConfig } from 'vite';

// 前台官网：React 18 + Vite + TypeScript + Tailwind（技术文档 1.2 / 5.1）
// SSG 预渲染与爬虫静态化在 M1-05 / M3-03 接入，此处为 M1-01 基础配置
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: {
      '/api': { target: 'http://localhost:8000', changeOrigin: true },
    },
  },
  build: {
    outDir: 'dist',
    sourcemap: false,
  },
});

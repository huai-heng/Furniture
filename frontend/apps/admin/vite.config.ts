import react from '@vitejs/plugin-react';
import { defineConfig } from 'vite';

// 后台管理：React 18 + Vite + Ant Design Pro（纯 SPA，技术文档 D2 / 5.1）
// 部署在 /admin/ 路径下，由 Nginx 回退到 /admin/index.html
export default defineConfig({
  base: '/admin/',
  plugins: [react()],
  server: {
    port: 5174,
    proxy: {
      '/api': { target: 'http://localhost:8000', changeOrigin: true },
    },
  },
  build: {
    outDir: 'dist',
    sourcemap: false,
  },
});

import { fileURLToPath, URL } from 'node:url'

import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import vueDevTools from 'vite-plugin-vue-devtools'

// https://vite.dev/config/
export default defineConfig({
  plugins: [
    vue(),
    vueDevTools(),
  ],
  resolve: {
    alias: {
      '@': fileURLToPath(new URL('./src', import.meta.url))
    },
  },
  server: {
    open: true, // 起動時にブラウザを自動で開く
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true, // バックエンドにホストヘッダを合わせる
        ws: true,           // WebSocketもプロキシ
        rewrite: (path) => path.replace(/^\/api/, '/api'), // パス書き換え
      },
    },
  }
})

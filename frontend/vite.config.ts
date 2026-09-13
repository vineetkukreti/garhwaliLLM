import { defineConfig, loadEnv } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig(({ mode }) => {
 const backendUrl = loadEnv(mode, '.', '').BACKEND_URL || 'http://localhost:8080';
 return {
  plugins: [react()],
  server: {
    port: 5173,
    proxy: {
      '/v1': {
        target: backendUrl,
        changeOrigin: true,
      },
      '/task': {
        target: backendUrl,
        changeOrigin: true,
      },
      '/submit': {
        target: backendUrl,
        changeOrigin: true,
      },
      '/skip': {
        target: backendUrl,
        changeOrigin: true,
      },
      '/config': {
        target: backendUrl,
        changeOrigin: true,
      },
      '/health': {
        target: backendUrl,
        changeOrigin: true,
      }
    }
  }
};
})

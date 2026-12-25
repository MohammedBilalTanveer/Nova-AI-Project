import { defineConfig } from 'vitest/config'
import react from '@vitejs/plugin-react'
import { fileURLToPath } from 'node:url'

export default defineConfig({
  plugins: [react()],
  test: {
    pool: 'forks',
    environment: 'jsdom',
    env: { VITE_API_BASE_URL: '' },
    globals: true,
    include: ['src/**/*.test.{ts,tsx}'],
    exclude: ['**/node_modules/**', '**/dist/**', '**/_reference/**'],
    setupFiles: ['./src/test/setup.ts'],
  },
  server: {
    port: 5173,
    strictPort: true,
    proxy: {
      '/api': {
        target: process.env.API_PROXY_TARGET || 'http://localhost:8000',
        changeOrigin: true,
      },
    },
  },
  build: {
    chunkSizeWarningLimit: 1600,
    rollupOptions: {
      output: {
        manualChunks(id) {
          if (id.includes('node_modules')) {
            if (/node_modules\/(react|react-dom|scheduler|react-router|@remix-run\/router|zustand|use-sync-external-store)/.test(id)) return 'react'
            if (id.includes('node_modules/three/')) return 'three'
            if (/node_modules\/(?:@react-three|three-stdlib|three-mesh-bvh|troika|maath|camera-controls)/.test(id)) return 'r3f'
          }
          return undefined
        },
      },
    },
  },
  resolve: { alias: { '@': fileURLToPath(new URL('./src', import.meta.url)) } },
})

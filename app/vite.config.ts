import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

// The app is published at the root of a GitHub Pages site that is served from a
// repository sub-path. A relative base resolves asset and fetch URLs against the
// document URL, so the built output does not encode the repository name and is
// unaffected by a rename of the organisation or the repository.
export default defineConfig({
  base: './',
  plugins: [react()],
  build: {
    // Retained as 'build' so the deploy workflow's publish_dir is unchanged.
    outDir: 'build',
  },
});

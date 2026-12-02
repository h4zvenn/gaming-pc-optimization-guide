import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://h4zvenn.github.io',
  base: '/trionix-gaming',
  output: 'static',
  trailingSlash: 'always',
  build: { format: 'directory' },
});

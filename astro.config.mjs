import {defineConfig} from 'astro/config';
export default defineConfig({base:process.env.SITE_BASE || "/",site:process.env.SITE_URL || 'http://localhost:4321',devToolbar:{enabled:false}});

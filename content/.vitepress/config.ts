// import { defineConfig } from 'vitepress';
import { groupIconMdPlugin, groupIconVitePlugin } from 'vitepress-plugin-group-icons'
import multimd_table_plugin from 'markdown-it-multimd-table';
import bracketedSpans from 'markdown-it-bracketed-spans';
import AutoImport from 'unplugin-auto-import/vite'
import fs from 'fs';
import sidebar from './sidebar.js';

// refer https://vitepress.vuejs.org/config/introduction for details
export default {
  title: 'Coding for TI84',
  description: 'A reference guide for the world’s most programmable calculator: the Texas TI-84+',
  cleanUrls: true,
  srcExclude: ['temp/**', '**/_partials/**'],
  lang: 'en-AU', // Use AU date format
  appearance: { initialValue: 'dark' },
  // lastUpdated: true,

  head: [
    // Social meta tags for better sharing on social media platforms
    // ['meta', { property: 'og:image', content: 'https://ti-powerpack.github.io/social.jpg' }],
    // ['meta', { property: 'og:image:width', content: '1586' }],
    // ['meta', { property: 'og:image:height', content: '784' }],
    // ['meta', { property: 'og:site_name', content: 'TI Basic Powerpack' }],
    // ['meta', { name: 'twitter:image', content: 'https://ti-powerpack.github.io/social.jpg' }],
  ],

  markdown: {
    typographer: true,	// enables curly quotes, en/em-dashes, ellipses (without (c)/(r)/(tm) symbol auto-replace)

    // Markdown plugins:
    config(md) {
      // Keep dashes, ellipses, and +- replacements, but stop (C)/(R)/(TM) turning into ©/®/™
      // (which breaks Z80 register/flag notation like "Carry (C)", "IN r (C)", and "Refresh (R)").
      const RARE_RE = /\+-|\.\.|\?\?\?\?|!!!!|,,|--/;
      md.core.ruler.at('replacements', (state) => {
        if (!state.md.options.typographer) return;
        for (let blkIdx = state.tokens.length - 1; blkIdx >= 0; blkIdx--) {
          const block = state.tokens[blkIdx];
          if (block.type !== 'inline' || !block.children || !RARE_RE.test(block.content)) continue;
          let insideAutolink = 0;
          for (let i = block.children.length - 1; i >= 0; i--) {
            const token = block.children[i];
            if (token.type === 'text' && !insideAutolink && RARE_RE.test(token.content)) {
              token.content = token.content
                .replace(/\+-/g, '±')
                .replace(/\.{2,}/g, '…').replace(/([?!])…/g, '$1..')
                .replace(/([?!]){4,}/g, '$1$1$1').replace(/,{2,}/g, ',')
                .replace(/(^|[^-])---(?=[^-]|$)/mg, '$1\u2014')
                .replace(/(^|\s)--(?=\s|$)/mg, '$1\u2013')
                .replace(/(^|[^-\s])--(?=[^-\s]|$)/mg, '$1\u2013');
            }
            if (token.type === 'link_open' && token.info === 'auto') insideAutolink--;
            if (token.type === 'link_close' && token.info === 'auto') insideAutolink++;
          }
        }
      });

      md.use(groupIconMdPlugin);
      md.use(multimd_table_plugin, {
        headerless: true,
        multiline: true,
      });
      md.use(bracketedSpans);
    },

    // Custom syntax highlighting:
    languages: [JSON.parse(fs.readFileSync('content/.vitepress/ti-basic.tmLanguage2.json', 'utf-8'))],
    defaultHighlightLang: '8xp',
    // theme: 'github-dark',
  },

  themeConfig: {
    // logo: '/favicon-96x96.png',

    // Last updated date in footer, formatted as "3 Jan 2026"
    lastUpdated: { formatOptions: {
        forceLocale: true, // Ensure the date format follows "lang" setting, above
        day: 'numeric',   // "3" (not "03")
        month: 'short',   // "Jan", "Feb", etc.
        year: 'numeric',  // "2026"
    }},

    nav: [
      {
        text: 'Quick References',
        activeMatch: '^(/ti-84-asm/(ram-vs-flash|ram-map-quick-ref)|/AGENT-INDEX|/models-and-ce)',
        items: [
          { text: 'Models & TI-84+ CE Guide', link: '/models-and-ce' },
          { text: 'RAM vs. Flash Programs', link: '/ti-84-asm/ram-vs-flash' },
          { text: 'RAM Map Quick Reference', link: '/ti-84-asm/ram-map-quick-ref' },
          { text: 'Agent Reference Index', link: '/AGENT-INDEX' },
        ],
      },
      { text: 'C Programming', link: '/ti-84-c/', activeMatch: '/ti-84-c/' },
      { text: 'Assembly Guide', link: '/ti-84-asm/dev-guide/introduction/', activeMatch: '/ti-84-asm/dev-guide/' },
      { text: 'Z80 CPU Manual', link: '/ti-84-asm/z80-manual/', activeMatch: '/ti-84-asm/z80-manual/' },
      { text: 'TI OS Routines', link: '/tios-system/', activeMatch: '/tios-system/' },
      // { text: 'Guide', link: '/what-is-powerpack' },
      // { text: 'Github', link: 'https://github.com/ti-powerpack/ti-powerpack.github.io' },

      // {
      //   text: 'Dropdown Menu',
      //   items: [
      //     { text: 'Item A', link: '/item-1' },
      //     { text: 'Item B', link: '/item-2' },
      //     { text: 'Item C', link: '/item-3' },
      //   ],
      // },

      // ...
    ],

    // sidebarMenuLabel: 'Guide Menu',
    sidebar: sidebar,

    outline: [2,3],

    // footer: {
    //   message: 'Released under the Apache 2.0 License. <br> Powerpack is not affiliated with Texas Instruments.', //<br> This software enhances the functionality of TI’s existing tools.',
    //   copyright: '',
    // },

    socialLinks: [
      { icon: 'github', link: 'https://github.com/CodingFor84/codingfor84.github.io' },
    ],

    editLink: {
      pattern: 'https://github.com/CodingFor84/codingfor84.github.io/edit/main/content/:path',
      text: 'Edit this page on GitHub',
    },

    search: {
      provider: 'local',
    },
  },
  vite: {
    resolve: {
      alias: {
		// Examples of customising certain components and remapping where they are loaded from
        // './VPLink.vue': '/.vitepress/components/VPLink.vue',
        // './VPSidebarItem.vue': '/.vitepress/components/VPSidebarItem.vue',
        './VPDoc.vue': '/.vitepress/components/VPDoc.vue',
      }
    },
    plugins: [
      AutoImport({
        imports: [ 'vitepress' ],
          /* {
            'vitepress': ['useData', 'useRouter', 'useRoute']
          }
        ], */
        vueTemplate: true,
        include: [/\.vue$/, /\.vue\?vue/, /\.md$/], // Auto-import in Vue and Markdown files
      }),
      groupIconVitePlugin({
        customIcon: {
          '.8xp': {
            light: '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-square-chart-gantt-icon lucide-square-chart-gantt"><rect width="18" height="18" x="3" y="3" rx="2"/><path d="M9 8h7"/><path d="M8 12h6"/><path d="M11 16h5"/></svg>',
            dark: '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#ccc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-square-chart-gantt-icon lucide-square-chart-gantt"><rect width="18" height="18" x="3" y="3" rx="2"/><path d="M9 8h7"/><path d="M8 12h6"/><path d="M11 16h5"/></svg>'
          },
        }
      }),
    ],
    server: {
      host: true,  // listen on all interfaces, to allow mobile access
      port: 5174,  // avoid colliding with another VitePress server on [::1]:5173 (macOS allows both :: and ::1)
    },
    css: {
      preprocessorOptions: {
        scss: {
          // Example: Suppress warnings from third-party dependencies
          quietDeps: true,
          // Example: Silence specific deprecation warnings (e.g., for legacy @import usage)
          // silenceDeprecations: ['import', 'global-builtin'],

        }
	    }
	  }
  },
};

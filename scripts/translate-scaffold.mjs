#!/usr/bin/env node
/**
 * Scaffolds ru/uz/tr MDX from English sources with link prefixing.
 * Run: node scripts/translate-scaffold.mjs
 */
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const root = path.join(__dirname, '..');
const LOCALES = ['ru', 'uz', 'tr'];
const SKIP_DIRS = new Set(['ru', 'uz', 'tr', 'node_modules', 'scripts', '.git']);

function listMdx(dir, base = '') {
  const entries = fs.readdirSync(dir, { withFileTypes: true });
  const files = [];
  for (const e of entries) {
    const rel = base ? `${base}/${e.name}` : e.name;
    const full = path.join(dir, e.name);
    if (e.isDirectory() && !SKIP_DIRS.has(e.name)) {
      files.push(...listMdx(full, rel));
    } else if (e.isFile() && e.name.endsWith('.mdx')) {
      files.push(rel);
    }
  }
  return files;
}

function prefixLinks(content, lang) {
  const prefix = `/${lang}`;
  content = content.replace(/href="\/(ru|uz|tr)\//g, 'href="/$1/');
  content = content.replace(/href="\/(?!ru\/|uz\/|tr\/|https?:\/\/|#)([^"]*)"/g, (_, p) => {
    return `href="${prefix}/${p}"`;
  });
  content = content.replace(/\]\(\/(?!ru\/|uz\/|tr\/|https?:\/\/|#)([^)]*)\)/g, (_, p) => `](${prefix}/${p})`);
  return content;
}

const files = listMdx(root);
console.log(`Found ${files.length} English MDX files`);

for (const lang of LOCALES) {
  let created = 0;
  for (const file of files) {
    const src = path.join(root, file);
    const dest = path.join(root, lang, file);
    if (fs.existsSync(dest)) continue;
    fs.mkdirSync(path.dirname(dest), { recursive: true });
    let content = fs.readFileSync(src, 'utf8');
    content = prefixLinks(content, lang);
    fs.writeFileSync(dest, content);
    created++;
  }
  console.log(`[${lang}] scaffolded ${created} new files`);
}

console.log('Scaffold complete (skipped existing files)');

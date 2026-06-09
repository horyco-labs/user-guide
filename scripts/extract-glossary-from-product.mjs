#!/usr/bin/env node
/**
 * Refresh POS nav terms in scripts/i18n/glossary.json from app_*.arb files.
 * Run from repo root: node horyco-user-guide/scripts/extract-glossary-from-product.mjs
 */
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const guideRoot = path.join(__dirname, '..');
const repoRoot = path.join(guideRoot, '..');
const glossaryPath = path.join(guideRoot, 'scripts/i18n/glossary.json');

function parseArb(filePath) {
  const text = fs.readFileSync(filePath, 'utf8');
  const entries = {};
  for (const line of text.split('\n')) {
    const m = line.match(/^\s*"([^"@][^"]*)"\s*:\s*"((?:\\.|[^"\\])*)"/);
    if (m) entries[m[1]] = m[2];
  }
  return entries;
}

const en = parseArb(path.join(repoRoot, 'horyco-pos/lib/l10n/app_en.arb'));
const ru = parseArb(path.join(repoRoot, 'horyco-pos/lib/l10n/app_ru.arb'));
const uz = parseArb(path.join(repoRoot, 'horyco-pos/lib/l10n/app_uz.arb'));

const navKeys = [
  ['posNavHome', 'Home'],
  ['posNavTables', 'Tables'],
  ['posNavOrders', 'Orders'],
  ['posNavCustomers', 'Customers'],
  ['posNavCheckHistory', 'Check history'],
  ['posNavKitchen', 'Kitchen'],
  ['orderCharge', 'Charge'],
];

const glossary = JSON.parse(fs.readFileSync(glossaryPath, 'utf8'));
for (const [key, label] of navKeys) {
  const enVal = en[key]?.replace(/\{[^}]+\}/g, '').trim() || label;
  glossary.terms[enVal] = glossary.terms[enVal] || {};
  if (ru[key]) glossary.terms[enVal].ru = ru[key].replace(/\{[^}]+\}/g, '').trim();
  if (uz[key]) glossary.terms[enVal].uz = uz[key].replace(/\{[^}]+\}/g, '').trim();
}

fs.writeFileSync(glossaryPath, JSON.stringify(glossary, null, 2) + '\n');
console.log('Updated glossary.json from POS arb files');

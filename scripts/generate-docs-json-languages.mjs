#!/usr/bin/env node
/** Generate navigation.languages block and locale redirects for docs.json */
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const docsPath = path.join(__dirname, '..', 'docs.json');
const docs = JSON.parse(fs.readFileSync(docsPath, 'utf8'));

const LABELS = {
  en: {
    tabGuide: 'User Guide',
    tabChangelog: "What's new",
    groups: {
      start: 'Start here',
      admin: 'Set up (Admin)',
      pos: 'Run service (POS)',
      equipment: 'Equipment',
      venues: 'Venue guides',
      help: 'Help',
      reference: 'Reference',
    },
    anchors: { open: 'Open Horyco', support: 'Support' },
    navbar: { website: 'Website', support: 'Support', primary: 'Open Horyco' },
    footer: {
      guide: 'Guide',
      product: 'Product',
      help: 'Help',
      getStarted: 'Get started',
      playbooks: 'Venue playbooks',
      limitations: 'Known limitations',
      glossary: 'Glossary',
      openAdmin: 'Open Admin',
      createAccount: 'Create account',
      whatsNew: "What's new",
      faq: 'FAQ',
      troubleshooting: 'Troubleshooting',
      contact: 'Contact support',
    },
    search: 'Search the guide…',
  },
  ru: {
    tabGuide: 'Руководство',
    tabChangelog: 'Что нового',
    groups: {
      start: 'Начало работы',
      admin: 'Настройка (Admin)',
      pos: 'Обслуживание (POS)',
      equipment: 'Оборудование',
      venues: 'Руководства для заведений',
      help: 'Справка',
      reference: 'Справочник',
    },
    anchors: { open: 'Открыть Horyco', support: 'Поддержка' },
    navbar: { website: 'Сайт', support: 'Поддержка', primary: 'Открыть Horyco' },
    footer: {
      guide: 'Руководство',
      product: 'Продукт',
      help: 'Справка',
      getStarted: 'Начало работы',
      playbooks: 'Руководства для заведений',
      limitations: 'Известные ограничения',
      glossary: 'Глоссарий',
      openAdmin: 'Открыть Admin',
      createAccount: 'Создать аккаунт',
      whatsNew: 'Что нового',
      faq: 'FAQ',
      troubleshooting: 'Устранение неполадок',
      contact: 'Связаться с поддержкой',
    },
    search: 'Поиск по руководству…',
  },
  uz: {
    tabGuide: "Qo'llanma",
    tabChangelog: 'Yangiliklar',
    groups: {
      start: 'Boshlash',
      admin: 'Sozlash (Admin)',
      pos: 'Xizmat (POS)',
      equipment: 'Jihozlar',
      venues: 'Muassasa qo\'llanmalari',
      help: 'Yordam',
      reference: 'Ma\'lumotnoma',
    },
    anchors: { open: 'Horyco ochish', support: 'Yordam' },
    navbar: { website: 'Veb-sayt', support: 'Yordam', primary: 'Horyco ochish' },
    footer: {
      guide: 'Qo\'llanma',
      product: 'Mahsulot',
      help: 'Yordam',
      getStarted: 'Boshlash',
      playbooks: 'Muassasa qo\'llanmalari',
      limitations: 'Ma\'lum cheklovlar',
      glossary: 'Lug\'at',
      openAdmin: 'Admin ochish',
      createAccount: 'Hisob yaratish',
      whatsNew: 'Yangiliklar',
      faq: 'FAQ',
      troubleshooting: 'Muammolarni bartaraf etish',
      contact: 'Qo\'llab-quvvatlash',
    },
    search: 'Qo\'llanmada qidirish…',
  },
  tr: {
    tabGuide: 'Kullanıcı Kılavuzu',
    tabChangelog: 'Yenilikler',
    groups: {
      start: 'Buradan başlayın',
      admin: 'Kurulum (Admin)',
      pos: 'Servis (POS)',
      equipment: 'Donanım',
      venues: 'Mekân rehberleri',
      help: 'Yardım',
      reference: 'Referans',
    },
    anchors: { open: 'Horyco\'yu aç', support: 'Destek' },
    navbar: { website: 'Web sitesi', support: 'Destek', primary: 'Horyco\'yu aç' },
    footer: {
      guide: 'Kılavuz',
      product: 'Ürün',
      help: 'Yardım',
      getStarted: 'Başlangıç',
      playbooks: 'Mekân rehberleri',
      limitations: 'Bilinen sınırlamalar',
      glossary: 'Sözlük',
      openAdmin: 'Admin\'i aç',
      createAccount: 'Hesap oluştur',
      whatsNew: 'Yenilikler',
      faq: 'SSS',
      troubleshooting: 'Sorun giderme',
      contact: 'Destekle iletişim',
    },
    search: 'Kılavuzda ara…',
  },
};

const LOCALES = ['en', 'ru', 'uz', 'tr'];

function prefixPages(pages, lang) {
  if (lang === 'en') return pages;
  return pages.map((item) => {
    if (typeof item === 'string') return `${lang}/${item}`;
    return {
      ...item,
      group: LABELS[lang].groups.reference,
      pages: item.pages.map((pg) => `${lang}/${pg}`),
    };
  });
}

function buildTabs(lang) {
  const L = LABELS[lang];
  const pre = lang === 'en' ? '' : `${lang}/`;

  return [
    {
      tab: L.tabGuide,
      groups: [
        {
          group: L.groups.start,
          pages: prefixPages(
            [
              'index',
              'getting-started/overview',
              'getting-started/create-account',
              'getting-started/pos-setup',
              'getting-started/first-sale',
              'help/known-limitations',
              'getting-started/glossary',
            ],
            lang
          ),
        },
        {
          group: L.groups.admin,
          pages: prefixPages(
            [
              'admin/dashboard',
              'admin/menu',
              'admin/branches',
              'admin/staff',
              'admin/orders',
              'admin/inventory',
              'admin/finance',
              'admin/customers-loyalty',
              'admin/analytics',
              'admin/settings',
              'admin/subscription-billing',
              {
                group: 'Reference',
                expanded: false,
                pages: ['admin/admin-basics', 'admin/profile-account', 'admin/analytics-views'],
              },
            ],
            lang
          ).map((item) =>
            typeof item === 'object' && item.group === 'Reference'
              ? { ...item, group: L.groups.reference }
              : item
          ),
        },
        {
          group: L.groups.pos,
          pages: prefixPages(
            [
              'pos/login-shifts',
              'pos/taking-orders',
              'pos/payments',
              'pos/orders-and-receipts',
              'pos/customers-loyalty',
              'pos/kitchen-kds',
              'pos/offline',
              {
                group: 'Reference',
                expanded: false,
                pages: [
                  'pos/roles-permissions',
                  'pos/receipts-fiscal',
                  'pos/refunds-voids',
                  'pos/allergens',
                  'pos/settings-terminal',
                ],
              },
            ],
            lang
          ).map((item) =>
            typeof item === 'object' && item.group === 'Reference'
              ? { ...item, group: L.groups.reference }
              : item
          ),
        },
        {
          group: L.groups.equipment,
          pages: prefixPages(
            [
              'hardware/configurations',
              'hardware/printers',
              'hardware/recommended-equipment',
              'hardware/network-checklist',
            ],
            lang
          ),
        },
        {
          group: L.groups.venues,
          root: `${pre}playbooks/index`,
          directory: 'accordion',
          pages: prefixPages(
            [
              'playbooks/coffee-shop',
              'playbooks/full-service',
              'playbooks/fast-food-qsr',
              'playbooks/bar-pub',
              'playbooks/bakery',
              'playbooks/food-truck',
              'playbooks/catering-events',
              'playbooks/uzbek-national-restaurant',
              'playbooks/multi-location-chain',
              'playbooks/delivery-kitchen',
            ],
            lang
          ),
        },
        {
          group: L.groups.help,
          pages: prefixPages(['help/faq', 'help/troubleshooting', 'help/contact-support'], lang),
        },
      ],
    },
    {
      tab: L.tabChangelog,
      icon: 'sparkles',
      pages: lang === 'en' ? ['changelog'] : [`${lang}/changelog`],
    },
  ];
}

const enLang = docs.navigation.languages.find((l) => l.language === 'en');
const socials = enLang?.footer?.socials ?? {
  website: 'https://horyco.com',
  linkedin: 'https://www.linkedin.com/company/horyco',
  instagram: 'https://instagram.com/horyco_com',
  telegram: 'https://t.me/horyco',
};

const languages = LOCALES.map((lang) => {
  const L = LABELS[lang];
  const href = (p) => (lang === 'en' ? p : `/${lang}${p}`);
  const entry = {
    language: lang,
    tabs: buildTabs(lang),
    navbar: {
      links: [
        { label: L.navbar.website, href: 'https://horyco.com' },
        { label: L.navbar.support, href: href('/help/contact-support') },
      ],
      primary: {
        type: 'button',
        label: L.navbar.primary,
        href: 'https://admin.horyco.com',
      },
    },
    footer: {
      socials,
      links: [
        {
          header: L.footer.guide,
          items: [
            { label: L.footer.getStarted, href: href('/getting-started/overview') },
            { label: L.footer.playbooks, href: href('/playbooks/index') },
            { label: L.footer.limitations, href: href('/help/known-limitations') },
            { label: L.footer.glossary, href: href('/getting-started/glossary') },
          ],
        },
        {
          header: L.footer.product,
          items: [
            { label: L.footer.openAdmin, href: 'https://admin.horyco.com' },
            { label: L.footer.createAccount, href: 'https://admin.horyco.com/auth/register' },
            { label: L.footer.whatsNew, href: href('/changelog') },
          ],
        },
        {
          header: L.footer.help,
          items: [
            { label: L.footer.faq, href: href('/help/faq') },
            { label: L.footer.troubleshooting, href: href('/help/troubleshooting') },
            { label: L.footer.contact, href: href('/help/contact-support') },
          ],
        },
      ],
    },
    search: { prompt: L.search },
  };
  if (lang === 'en') entry.default = true;
  return entry;
});

docs.navigation = {
  global: {
    anchors: [
      {
        anchor: 'Open Horyco',
        icon: 'external-link',
        href: 'https://admin.horyco.com',
      },
    ],
  },
  languages,
};

// Locale-prefixed redirects for legacy paths
const baseRedirects = (docs.redirects ?? []).filter((r) => !/^\/(ru|uz|tr)\//.test(r.source));
const localeRedirects = [];
for (const lang of ['ru', 'uz', 'tr']) {
  for (const r of baseRedirects) {
    if (r.source === '/') continue;
    localeRedirects.push({
      source: `/${lang}${r.source}`,
      destination: `/${lang}${r.destination}`,
    });
  }
}
docs.redirects = [...baseRedirects, ...localeRedirects];

fs.writeFileSync(docsPath, JSON.stringify(docs, null, 2) + '\n');
console.log('Updated docs.json with navigation.languages (en, ru, uz, tr) and locale redirects');

/**
 * Single source of truth for site-wide details.
 *
 * Contact details left as empty strings show on the site as a highlighted
 * placeholder (e.g. "[Phone]") until they're filled in, so nothing is
 * silently missing. The exceptions are OPTIONAL_DETAILS below, which are
 * simply hidden while empty. Fill them in here and every page updates.
 */
export interface SiteConfig {
  name: string;
  url: string;
  description: string;
  locale: string;
  areaServed: string;
  contact: {
    phone: string;
    fax: string;
    email: string;
    /** HealthLink / Medical Objects ID for secure referrals */
    secureMessaging: string;
    street: string;
    suburb: string;
    state: string;
    postcode: string;
    hours: string;
  };
  abn: string;
}

export const SITE: SiteConfig = {
  name: 'HeartSpan',
  url: 'https://heartspan.com.au',
  description:
    'HeartSpan is a Gold Coast cardiology service for children, teenagers and adults: cardiologist consultations, echocardiography, and Holter and event monitoring.',
  locale: 'en-AU',
  areaServed: 'Gold Coast, QLD',

  contact: {
    phone: '(07) 5539 4961',
    fax: '(07) 5527 8438',
    email: 'admin@auspaeds.com.au',
    secureMessaging: '',
    street: 'Pacific Private Clinic, Suite 1, Level 6, 123 Nerang Street',
    suburb: 'Southport',
    state: 'QLD',
    postcode: '4215',
    hours: 'Monday to Friday, 8am to 5pm',
  },
  abn: '',
};

/** Placeholder text shown for each detail until it's filled in above. */
export const PLACEHOLDERS = {
  phone: 'Phone',
  fax: 'Fax',
  email: 'Email',
  secureMessaging: 'HealthLink / Medical Objects ID',
  street: 'Street address',
  suburb: 'Suburb',
  postcode: 'Postcode',
  hours: 'Opening hours, e.g. Monday to Friday, 8am to 5pm',
  abn: 'ABN',
} as const;

export type DetailField = keyof typeof PLACEHOLDERS;

/** Details that are hidden, with their label, rather than shown as a placeholder while empty. */
export const OPTIONAL_DETAILS: DetailField[] = ['abn', 'secureMessaging'];

export function detailValue(field: DetailField): string {
  return field === 'abn' ? SITE.abn : SITE.contact[field];
}

/** True when a detail should be shown: it has a value, or it's required (so shows a placeholder). */
export function showDetail(field: DetailField): boolean {
  return Boolean(detailValue(field)) || !OPTIONAL_DETAILS.includes(field);
}

export const NAV = [
  { label: 'Services', href: '/services' },
  { label: 'Children', href: '/paediatric-cardiology' },
  { label: 'Adult congenital', href: '/adult-congenital-heart-disease' },
  { label: 'For doctors', href: '/referrers' },
  { label: 'Patients', href: '/patients' },
  { label: 'About', href: '/about' },
  { label: 'Contact', href: '/contact' },
] as const;

export const SERVICES = [
  { label: 'Cardiology consultations', href: '/cardiology-consultations' },
  { label: 'Echocardiography', href: '/echocardiography' },
  { label: 'Holter and event monitoring', href: '/holter-monitoring' },
  { label: 'Paediatric cardiology', href: '/paediatric-cardiology' },
  { label: 'Adult congenital heart disease', href: '/adult-congenital-heart-disease' },
] as const;

export const INFO_LINKS = [
  { label: 'Patients', href: '/patients' },
  { label: 'Forms', href: '/forms' },
  { label: 'For referring doctors', href: '/referrers' },
  { label: 'About', href: '/about' },
  { label: 'Contact', href: '/contact' },
  { label: 'Privacy', href: '/privacy' },
] as const;

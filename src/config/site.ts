/**
 * Single source of truth for site-wide details.
 *
 * Contact details left as empty strings show on the site as a highlighted
 * placeholder (e.g. "[Phone]") until they're filled in, so nothing is
 * silently missing. Fill them in here and every page updates.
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
  name: 'Heart SPAN',
  // TODO: confirm the production domain before launch.
  url: 'https://www.heartspan.com.au',
  description:
    'Heart SPAN is a Gold Coast cardiology service for children, teenagers and adults: consultations, echocardiography, stress tests, Holter monitoring and pacemaker checks.',
  locale: 'en-AU',
  areaServed: 'Gold Coast, QLD',

  contact: {
    phone: '',
    fax: '',
    email: '',
    secureMessaging: '',
    street: '',
    suburb: '',
    state: 'QLD',
    postcode: '',
    hours: '',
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
  { label: 'Stress testing', href: '/stress-testing' },
  { label: 'Heart rhythm and blood pressure monitoring', href: '/holter-monitoring' },
  { label: 'Pacemaker and defibrillator clinic', href: '/pacemaker-clinic' },
  { label: 'Paediatric cardiology', href: '/paediatric-cardiology' },
  { label: 'Adult congenital heart disease', href: '/adult-congenital-heart-disease' },
] as const;

export const INFO_LINKS = [
  { label: 'Patients', href: '/patients' },
  { label: 'For referring doctors', href: '/referrers' },
  { label: 'About', href: '/about' },
  { label: 'Contact', href: '/contact' },
  { label: 'Privacy', href: '/privacy' },
] as const;

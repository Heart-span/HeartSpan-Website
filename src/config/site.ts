/**
 * Single source of truth for site-wide details.
 * Anything left as an empty string is simply hidden on the site and left
 * out of the structured data, so it's safe to fill these in gradually.
 */
interface SiteConfig {
  name: string;
  url: string;
  tagline: string;
  description: string;
  locale: string;
  contact: {
    phone: string;
    fax: string;
    email: string;
    referralEmail: string;
    address: { street: string; suburb: string; state: string; postcode: string; country: string };
    hours: string;
  };
  social: { linkedin: string; facebook: string; instagram: string };
}

export const SITE: SiteConfig = {
  name: 'Heart SPAN',
  // TODO: confirm the production domain before launch.
  url: 'https://www.heartspan.com.au',
  tagline: 'Cardiology care that spans a lifetime',
  description:
    'Heart SPAN is a cardiology service caring for patients from childhood through adulthood, with consultations, cardiac investigations and ongoing heart care in one place.',
  locale: 'en-AU',

  contact: {
    phone: '', // e.g. '07 5555 5555'
    fax: '',
    email: '', // e.g. 'reception@heartspan.com.au'
    referralEmail: '',
    address: {
      street: '',
      suburb: '',
      state: 'QLD',
      postcode: '',
      country: 'AU',
    },
    hours: '', // e.g. 'Monday to Friday, 8:00am – 5:00pm'
  },

  social: {
    linkedin: '',
    facebook: '',
    instagram: '',
  },
};

export const NAV = [
  { label: 'Services', href: '/services' },
  { label: 'About', href: '/about' },
  { label: 'For referrers', href: '/referrers' },
  { label: 'Contact', href: '/contact' },
] as const;

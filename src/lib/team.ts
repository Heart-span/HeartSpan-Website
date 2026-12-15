import { getCollection, type CollectionEntry } from 'astro:content';

export type TeamMember = CollectionEntry<'team'>;

/** Headings for each group, in the order they appear on the About page. */
export const TEAM_GROUPS = [
  { key: 'cardiologists', heading: 'Cardiologists' },
  { key: 'specialists', heading: 'Other specialists' },
  { key: 'cardiac-scientists', heading: 'Cardiac scientists' },
  { key: 'sonographers', heading: 'Cardiac sonographers' },
  { key: 'nurses', heading: 'Nursing' },
  { key: 'medical', heading: 'Medical team' },
  { key: 'admin', heading: 'Practice team' },
] as const;

/** Published team members, sorted by group then order then name. */
export async function getTeam(): Promise<TeamMember[]> {
  const people = await getCollection('team', ({ data }) => !data.draft);
  const groupIndex = (m: TeamMember) => TEAM_GROUPS.findIndex((g) => g.key === m.data.group);
  return people.sort(
    (a, b) =>
      groupIndex(a) - groupIndex(b) ||
      a.data.order - b.data.order ||
      a.data.name.localeCompare(b.data.name),
  );
}

/** Initials for the placeholder avatar, ignoring titles like "Dr". */
export function initials(name: string): string {
  return name
    .replace(/^(Dr|Prof|Professor|A\/Prof|Mr|Mrs|Ms|Miss)\.?\s+/i, '')
    .split(/\s+/)
    .filter(Boolean)
    .map((w) => w[0]!.toUpperCase())
    .slice(0, 2)
    .join('');
}

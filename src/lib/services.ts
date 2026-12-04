import { getCollection } from 'astro:content';

/** Published services, in display order. */
export async function getServices() {
  const services = await getCollection('services', ({ data }) => !data.draft);
  return services.sort((a, b) => a.data.order - b.data.order);
}

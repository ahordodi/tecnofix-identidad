// Loads every style pack from styles/<family>/<id>/pack.json. The pack folder is the only place where a pack's data lives.
import { existsSync, readFileSync, readdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

export const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const json = (f) => JSON.parse(readFileSync(f, 'utf8'));

/** { id: { title, blurb } } in display order */
export const families = json(join(ROOT, 'catalog', 'families.json'));
export const packDir = (p) => join(ROOT, 'styles', p.family, p.id);

/** all packs, in family order and then by title */
export function loadPacks() {
  return Object.keys(families).flatMap((family) => {
    const dir = join(ROOT, 'styles', family);
    return readdirSync(dir).filter((d) => existsSync(join(dir, d, 'pack.json'))).map((d) => json(join(dir, d, 'pack.json'))).sort((a, b) => a.title.localeCompare(b.title));
  });
}

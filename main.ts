// News image entry: copy the poster to /output/entry.png.
//
// The poster itself (entry.png) is drawn by draw_poster.py from real
// reporting of Friday 27 November 2026. This program only hands it in,
// so both grader runs write exactly the same bytes.
import { copyFileSync, mkdirSync, statSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const here = dirname(fileURLToPath(import.meta.url));

mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, 'entry.png'), join(outDir, 'entry.png'));

// The gate refuses images over 1 MiB, so fail loudly instead of
// handing in an entry the scorer would list with 0.
const size = statSync(join(outDir, 'entry.png')).size;
if (size > 1048576) {
  throw new Error(`entry.png is ${size} bytes, over the 1 MiB limit`);
}
console.log(`wrote entry.png (${size} bytes)`);

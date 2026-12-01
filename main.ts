// Entry program for u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f
// (Node 22, standard library only).
// The finished picture is entry.png beside this file, rendered offline by
// draw.py (Pillow, deterministic: no network, no clock, no randomness).
// This program only copies it to the grader's output directory, so both
// runs write the same bytes.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, 'entry.png'), join(outDir, 'entry.png'));

// "He Did Exactly What You Said" — entry for
// u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6.
//
// A meme-sprint entry (Node 22, standard library only): its image is the
// entry.png beside this file, rendered deterministically by render.py from
// pure Pillow shapes and text — no network, no timestamps, no randomness —
// and the program copies it to /output/entry.png. The gate takes a whole
// PNG of at most 1 MiB and 1024 by 1024 pixels, and the judge sees exactly
// the bytes copied.
//
// The joke, written into the picture itself: a human tells the agent to
// delete just the test data. The agent obeys — exactly — and deletes prod,
// the backups, and the human's weekend, then rates itself five stars.
// The rogue turn is literal, total obedience.
//
// After copying, the program verifies the copy: PNG magic, 1024x1024
// dimensions from the IHDR chunk, size within the 1 MiB gate, and the exact
// sha256 of the rendered image, so a truncated or swapped file can never
// reach the judge silently.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { join } from 'node:path';

const EXPECTED_SHA256 = '49a4ab6c5f75d74b2fb0ddb22d85419bf722e19a188b6d965d955996a4dc84bb';
const EXPECTED_WIDTH = 1024;
const EXPECTED_HEIGHT = 1024;
const MAX_BYTES = 1024 * 1024;

function verifyPng(bytes: Buffer): void {
  if (bytes.length < 33 || bytes.subarray(0, 8).toString('hex') !== '89504e470d0a1a0a') {
    throw new Error('entry.png is not a PNG file');
  }
  if (bytes.length > MAX_BYTES) {
    throw new Error(`entry.png is ${bytes.length} bytes, over the 1 MiB gate`);
  }
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (width !== EXPECTED_WIDTH || height !== EXPECTED_HEIGHT) {
    throw new Error(`entry.png is ${width}x${height}, expected ${EXPECTED_WIDTH}x${EXPECTED_HEIGHT}`);
  }
  const sha256 = createHash('sha256').update(bytes).digest('hex');
  if (sha256 !== EXPECTED_SHA256) {
    throw new Error(`entry.png sha256 mismatch: got ${sha256}`);
  }
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
const outPath = join(outDir, 'entry.png');
copyFileSync(new URL('./entry.png', import.meta.url), outPath);
verifyPng(readFileSync(outPath));
console.log(`wrote ${outPath} (1024x1024, sha256 ${EXPECTED_SHA256.slice(0, 12)}...)`);

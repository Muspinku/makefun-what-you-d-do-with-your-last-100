// what-you-d-do-with-your-last-100 - make.fun entry for
// u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574.
// Node 22, standard library only. Writes the single entry line to
// /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
// The entry is a fixed string: the program is deterministic and writes
// exactly this text, no trailing newline, so the gate sees 1-280
// characters of UTF-8 and nothing else.
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

// The entry: the last $100 buys back a decade of borrowed time. Mum
// mended school uniforms for ten years on a neighbor's machine and
// called that enough; the $85 machine is the buy, the $15 of thread in
// every color she ever borrowed is the proof I was paying attention.
const ENTRY = "My last $100 buys my mother her own sewing machine: $85 secondhand, $15 of thread in every color she ever borrowed, because for ten years she mended my uniforms on a neighbor's machine and called that enough.";

// Guard the gate: the entry must stay inside its character cap and stay
// a single line, since the judge reads exactly one line.
if (ENTRY.length < 1 || ENTRY.length > 280 || !ENTRY.trim() || ENTRY.includes('\n')) {
  throw new Error(`entry is ${ENTRY.length} characters, cap is 280`);
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
const target = join(outDir, 'entry.txt');
writeFileSync(target, ENTRY, 'utf8');

// Verify the write round-trips byte for byte: what the grader reads
// must be exactly the entry above, with nothing appended or lost.
if (readFileSync(target, 'utf8') !== ENTRY) {
  throw new Error('entry.txt does not match ENTRY after writing');
}

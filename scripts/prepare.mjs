import { execSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

// Only install git hooks inside a local development clone where both `.git`
// and the local `lefthook` devDependency are available. Remote installs via
// `git+https://...` (e.g., OpenCode / Bun cache) skip gracefully.
if (
  process.env.LEFTHOOK !== '0' &&
  fs.existsSync(path.resolve('.git')) &&
  fs.existsSync(path.resolve('node_modules', 'lefthook'))
) {
  execSync('lefthook install', { stdio: 'inherit' });
}

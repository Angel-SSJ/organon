import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

function detectPython(): string {
  for (const candidate of ['python3', 'python']) {
    const res = spawnSync(candidate, ['--version'], { stdio: 'pipe', encoding: 'utf8' });
    if (res.status === 0) {
      return candidate;
    }
  }
  throw new Error('Python 3 (>= 3.10) is required to run plugin validators.');
}

function runCommand(cmd: string, args: string[], cwd: string, label: string): void {
  console.log(`\n==> ${label}`);
  const res = spawnSync(cmd, args, { cwd, stdio: 'inherit' });
  if (res.status !== 0) {
    throw new Error(`${label} failed with exit code ${res.status ?? 1}`);
  }
}

export function checkAllPlugins(rootDir: string = process.cwd()): { checkedPlugins: string[] } {
  const pluginsDir = path.join(rootDir, 'plugins');
  if (!fs.existsSync(pluginsDir)) {
    console.log('Plugin validators skipped (no plugins/ directory found).');
    return { checkedPlugins: [] };
  }

  const pluginDirs = fs
    .readdirSync(pluginsDir, { withFileTypes: true })
    .filter((entry) => entry.isDirectory())
    .map((entry) => entry.name)
    .sort();

  if (pluginDirs.length === 0) {
    console.log('Plugin validators skipped (no plugins registered yet).');
    return { checkedPlugins: [] };
  }

  const python = detectPython();
  const checkedPlugins: string[] = [];

  for (const pluginId of pluginDirs) {
    const pluginRoot = path.join(pluginsDir, pluginId);
    const validatorPath = path.join(pluginRoot, 'scripts', 'validate-package.py');
    if (fs.existsSync(validatorPath)) {
      runCommand(python, [validatorPath], rootDir, `${pluginId}: validate-package.py`);
      runCommand(
        python,
        [validatorPath, '--self-test'],
        rootDir,
        `${pluginId}: validate-package.py --self-test`,
      );
      checkedPlugins.push(pluginId);
    }

    const vocabScript = path.join(
      pluginRoot,
      'skills',
      'task-writing',
      'scripts',
      'vocabulary.mjs',
    );
    if (fs.existsSync(vocabScript)) {
      runCommand(process.execPath, [vocabScript], rootDir, `${pluginId}: vocabulary.mjs`);
    }

    const checkerTestsDir = path.join(pluginRoot, 'tests', 'checker');
    if (fs.existsSync(checkerTestsDir)) {
      runCommand(
        python,
        ['-m', 'unittest', 'discover', '-s', checkerTestsDir, '-v'],
        rootDir,
        `${pluginId}: checker unittest suite`,
      );
    }
  }

  console.log(`\nAll plugin validators passed (${checkedPlugins.length} plugin(s) verified).`);
  return { checkedPlugins };
}

function isMainModule(): boolean {
  const entry = process.argv[1];
  return Boolean(entry && import.meta.url === pathToFileURL(path.resolve(entry)).href);
}

if (isMainModule()) {
  try {
    checkAllPlugins(process.cwd());
  } catch (err) {
    console.error(`ERROR: ${(err as Error).message}`);
    process.exit(1);
  }
}

import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { parse as parseToml } from 'smol-toml';
import { parse as parseYaml } from 'yaml';

export interface VersionTarget {
  file: string;
  format: 'json' | 'toml' | 'yaml';
  path: string;
}

export interface VersionBumpConfig {
  sourceOfTruth: {
    file: string;
    path: string;
  };
  targets: VersionTarget[];
  syncPluginManifests?: boolean;
  pluginVersionSync?: boolean;
  audit?: {
    exclude?: string[];
  };
}

const SEMVER_RE = /^(\d+)\.(\d+)\.(\d+)(-[0-9A-Za-z.-]+)?$/;

const PLUGIN_MANIFEST_CANDIDATES = [
  'plugin.json',
  '.claude-plugin/plugin.json',
  '.cursor-plugin/plugin.json',
  '.codex-plugin/plugin.json',
  '.antigravity-plugin/plugin.json',
  '.kimi-plugin/plugin.json',
  'kimi.plugin.json',
  'resource-manifest.json',
];

export function computeNextVersion(current: string, bumpArg: string): string {
  if (SEMVER_RE.test(bumpArg)) {
    return bumpArg;
  }
  const match = SEMVER_RE.exec(current);
  if (!match) {
    throw new Error(`Invalid current semver version: "${current}"`);
  }
  const major = Number(match[1]);
  const minor = Number(match[2]);
  const patch = Number(match[3]);

  if (bumpArg === 'major') {
    return `${major + 1}.0.0`;
  }
  if (bumpArg === 'minor') {
    return `${major}.${minor + 1}.0`;
  }
  if (bumpArg === 'patch') {
    return `${major}.${minor}.${patch + 1}`;
  }
  throw new Error(
    `Invalid version argument "${bumpArg}". Use "patch", "minor", "major", or explicit "X.Y.Z".`,
  );
}

function getByDotPath(obj: unknown, dotPath: string): unknown {
  let cursor: unknown = obj;
  for (const segment of dotPath.split('.')) {
    if (cursor === null || cursor === undefined || typeof cursor !== 'object') {
      return undefined;
    }
    cursor = (cursor as Record<string, unknown>)[segment];
  }
  return cursor;
}

function setByDotPath(obj: Record<string, unknown>, dotPath: string, value: string): void {
  const segments = dotPath.split('.');
  let cursor: Record<string, unknown> = obj;
  for (let i = 0; i < segments.length - 1; i += 1) {
    const key = segments[i];
    const next = cursor[key];
    if (typeof next !== 'object' || next === null) {
      throw new Error(`Path "${dotPath}" does not exist in target object`);
    }
    cursor = next as Record<string, unknown>;
  }
  const finalKey = segments[segments.length - 1];
  cursor[finalKey] = value;
}

function discoverPluginTargets(rootDir: string, pluginId: string): VersionTarget[] {
  const targets: VersionTarget[] = [];
  const pluginDir = path.join(rootDir, 'plugins', pluginId);
  if (!fs.existsSync(pluginDir)) {
    throw new Error(`Plugin directory does not exist: plugins/${pluginId}`);
  }

  for (const relManifest of PLUGIN_MANIFEST_CANDIDATES) {
    const fullPath = path.join(pluginDir, relManifest);
    if (!fs.existsSync(fullPath)) {
      continue;
    }
    const parsed = JSON.parse(fs.readFileSync(fullPath, 'utf8')) as Record<string, unknown>;
    if (typeof parsed.version === 'string') {
      targets.push({
        file: `plugins/${pluginId}/${relManifest}`,
        format: 'json',
        path: 'version',
      });
    }
  }

  const claudeMarketplacePath = path.join(rootDir, '.claude-plugin', 'marketplace.json');
  if (fs.existsSync(claudeMarketplacePath)) {
    const marketplace = JSON.parse(fs.readFileSync(claudeMarketplacePath, 'utf8')) as {
      plugins?: Array<{ name?: string; version?: string }>;
    };
    if (Array.isArray(marketplace.plugins)) {
      marketplace.plugins.forEach((plugin, index) => {
        if (plugin.name === pluginId && typeof plugin.version === 'string') {
          targets.push({
            file: '.claude-plugin/marketplace.json',
            format: 'json',
            path: `plugins.${index}.version`,
          });
        }
      });
    }
  }

  const kimiMarketplacePath = path.join(rootDir, '.kimi-plugin', 'marketplace.json');
  if (fs.existsSync(kimiMarketplacePath)) {
    const marketplace = JSON.parse(fs.readFileSync(kimiMarketplacePath, 'utf8')) as {
      plugins?: Array<{ id?: string; version?: string }>;
    };
    if (Array.isArray(marketplace.plugins)) {
      marketplace.plugins.forEach((plugin, index) => {
        if (plugin.id === pluginId && typeof plugin.version === 'string') {
          targets.push({
            file: '.kimi-plugin/marketplace.json',
            format: 'json',
            path: `plugins.${index}.version`,
          });
        }
      });
    }
  }

  return targets;
}

function discoverDynamicTargets(rootDir: string, config: VersionBumpConfig): VersionTarget[] {
  const targets: VersionTarget[] = [...config.targets];
  if (!config.syncPluginManifests) {
    return targets;
  }

  const pluginsDir = path.join(rootDir, 'plugins');
  if (!fs.existsSync(pluginsDir)) {
    return targets;
  }

  for (const entry of fs.readdirSync(pluginsDir, { withFileTypes: true })) {
    if (!entry.isDirectory()) {
      continue;
    }
    targets.push(...discoverPluginTargets(rootDir, entry.name));
  }

  return targets;
}

function readTargetVersion(rootDir: string, target: VersionTarget): string | undefined {
  const fullPath = path.join(rootDir, target.file);
  if (!fs.existsSync(fullPath)) {
    return undefined;
  }
  const raw = fs.readFileSync(fullPath, 'utf8');
  if (target.format === 'json') {
    const value = getByDotPath(JSON.parse(raw), target.path);
    return typeof value === 'string' ? value : undefined;
  }
  if (target.format === 'toml') {
    const value = getByDotPath(parseToml(raw), target.path);
    return typeof value === 'string' ? value : undefined;
  }
  const value = getByDotPath(parseYaml(raw), target.path);
  return typeof value === 'string' ? value : undefined;
}

function writeTargetVersion(rootDir: string, target: VersionTarget, nextVersion: string): void {
  const fullPath = path.join(rootDir, target.file);
  const raw = fs.readFileSync(fullPath, 'utf8');

  if (target.format === 'json') {
    const parsed = JSON.parse(raw) as Record<string, unknown>;
    setByDotPath(parsed, target.path, nextVersion);
    fs.writeFileSync(fullPath, `${JSON.stringify(parsed, null, 2)}\n`, 'utf8');
    return;
  }

  if (target.format === 'toml') {
    const key = target.path.split('.').at(-1) ?? 'version';
    const regex = new RegExp(`^(\\s*${key}\\s*=\\s*["'])([^"']+)(["'])`, 'm');
    if (!regex.test(raw)) {
      throw new Error(`Could not find TOML key "${key}" in ${target.file}`);
    }
    fs.writeFileSync(fullPath, raw.replace(regex, `$1${nextVersion}$3`), 'utf8');
    return;
  }

  const key = target.path.split('.').at(-1) ?? 'version';
  const regex = new RegExp(`^(\\s*${key}:\\s*["']?)([^"'\\r\\n]+)(["']?)`, 'm');
  if (!regex.test(raw)) {
    throw new Error(`Could not find YAML key "${key}" in ${target.file}`);
  }
  fs.writeFileSync(fullPath, raw.replace(regex, `$1${nextVersion}$3`), 'utf8');
}

export function loadBumpConfig(rootDir: string): VersionBumpConfig {
  const configPath = path.join(rootDir, '.version-bump.json');
  if (!fs.existsSync(configPath)) {
    throw new Error('Missing .version-bump.json at repository root');
  }
  return JSON.parse(fs.readFileSync(configPath, 'utf8')) as VersionBumpConfig;
}

export function checkVersions(rootDir: string = process.cwd()): {
  expected: string;
  mismatches: string[];
  checked: number;
  plugins: Record<string, string>;
} {
  const config = loadBumpConfig(rootDir);
  const expected = readTargetVersion(rootDir, {
    file: config.sourceOfTruth.file,
    format: 'json',
    path: config.sourceOfTruth.path,
  });
  if (!expected) {
    throw new Error(
      `Could not read source-of-truth version from ${config.sourceOfTruth.file}:${config.sourceOfTruth.path}`,
    );
  }

  const targets = discoverDynamicTargets(rootDir, config);
  const mismatches: string[] = [];
  let checked = targets.length;
  const plugins: Record<string, string> = {};

  for (const target of targets) {
    const actual = readTargetVersion(rootDir, target);
    if (actual !== expected) {
      mismatches.push(
        `${target.file} (${target.path}): expected "${expected}", found "${actual ?? 'missing'}"`,
      );
    }
  }

  // Independent per-plugin internal consistency check (Option A dual-track mode).
  if (!config.syncPluginManifests && config.pluginVersionSync !== false) {
    const pluginsDir = path.join(rootDir, 'plugins');
    if (fs.existsSync(pluginsDir)) {
      for (const entry of fs.readdirSync(pluginsDir, { withFileTypes: true })) {
        if (!entry.isDirectory()) {
          continue;
        }
        const pluginTargets = discoverPluginTargets(rootDir, entry.name);
        if (pluginTargets.length === 0) {
          continue;
        }
        const pluginExpected = readTargetVersion(rootDir, pluginTargets[0]);
        if (!pluginExpected) {
          mismatches.push(`${pluginTargets[0].file}: missing plugin version`);
          continue;
        }
        plugins[entry.name] = pluginExpected;
        checked += pluginTargets.length;
        for (const target of pluginTargets) {
          const actual = readTargetVersion(rootDir, target);
          if (actual !== pluginExpected) {
            mismatches.push(
              `${target.file} (${target.path}): expected "${pluginExpected}" (from ${pluginTargets[0].file}), found "${actual ?? 'missing'}"`,
            );
          }
        }
      }
    }
  }

  return { expected, mismatches, checked, plugins };
}

export function auditStaleVersions(
  rootDir: string = process.cwd(),
  staleVersion?: string,
  pluginId?: string,
): {
  expected: string;
  mismatches: string[];
  staleHits: string[];
} {
  const check = checkVersions(rootDir);
  const config = loadBumpConfig(rootDir);
  const excluded = new Set(config.audit?.exclude ?? []);
  const staleHits: string[] = [];

  const targetExpected = pluginId ? (check.plugins[pluginId] ?? check.expected) : check.expected;
  if (!staleVersion || staleVersion === targetExpected) {
    return { expected: targetExpected, mismatches: check.mismatches, staleHits };
  }

  const scanRoot = pluginId ? path.join(rootDir, 'plugins', pluginId) : rootDir;
  const scanDir = (dir: string): void => {
    for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
      const fullPath = path.join(dir, entry.name);
      const relative = path.relative(rootDir, fullPath).replaceAll('\\', '/');
      if (excluded.has(entry.name) || excluded.has(relative)) {
        continue;
      }
      if (entry.isDirectory()) {
        scanDir(fullPath);
      } else if (entry.isFile()) {
        const content = fs.readFileSync(fullPath, 'utf8');
        if (content.includes(staleVersion)) {
          staleHits.push(`${relative}: still references "${staleVersion}"`);
        }
      }
    }
  };

  if (fs.existsSync(scanRoot)) {
    scanDir(scanRoot);
  }
  return { expected: targetExpected, mismatches: check.mismatches, staleHits };
}

export function bumpVersions(
  bumpArg: string,
  rootDir: string = process.cwd(),
): { previous: string; next: string; updatedFiles: string[] } {
  const config = loadBumpConfig(rootDir);
  const previous = readTargetVersion(rootDir, {
    file: config.sourceOfTruth.file,
    format: 'json',
    path: config.sourceOfTruth.path,
  });
  if (!previous) {
    throw new Error(`Could not read current version from ${config.sourceOfTruth.file}`);
  }

  const next = computeNextVersion(previous, bumpArg);
  const targets = discoverDynamicTargets(rootDir, config);
  const updated = new Set<string>();

  for (const target of targets) {
    writeTargetVersion(rootDir, target, next);
    updated.add(target.file);
  }

  return { previous, next, updatedFiles: [...updated] };
}

export function bumpPluginVersions(
  pluginId: string,
  bumpArg: string,
  rootDir: string = process.cwd(),
): { pluginId: string; previous: string; next: string; updatedFiles: string[] } {
  const targets = discoverPluginTargets(rootDir, pluginId);
  if (targets.length === 0) {
    throw new Error(`No versioned manifests found for plugin "${pluginId}"`);
  }
  const previous = readTargetVersion(rootDir, targets[0]);
  if (!previous) {
    throw new Error(`Could not read current version from ${targets[0].file}`);
  }

  const next = computeNextVersion(previous, bumpArg);
  const updated = new Set<string>();
  for (const target of targets) {
    writeTargetVersion(rootDir, target, next);
    updated.add(target.file);
  }

  return { pluginId, previous, next, updatedFiles: [...updated] };
}

function isMainModule(): boolean {
  const entry = process.argv[1];
  return Boolean(entry && import.meta.url === pathToFileURL(path.resolve(entry)).href);
}

if (isMainModule()) {
  const args = process.argv.slice(2);
  if (args.length === 0 || args.includes('--help') || args.includes('-h')) {
    console.log(
      [
        'Usage:',
        '  node scripts/bump-version.ts <patch|minor|major|X.Y.Z>',
        '  node scripts/bump-version.ts --plugin <id> <patch|minor|major|X.Y.Z>',
        '  node scripts/bump-version.ts --check',
        '  node scripts/bump-version.ts --audit [--plugin <id>] [stale-version]',
      ].join('\n'),
    );
    process.exit(0);
  }

  if (args[0] === '--check') {
    const result = checkVersions(process.cwd());
    if (result.mismatches.length > 0) {
      for (const m of result.mismatches) {
        console.error(`MISMATCH: ${m}`);
      }
      process.exit(1);
    }
    const pluginSummary = Object.entries(result.plugins)
      .map(([id, ver]) => `${id}@${ver}`)
      .join(', ');
    console.log(
      `Version check passed: organon@${result.expected}${pluginSummary ? ` [${pluginSummary}]` : ''} (${result.checked} target(s) in sync).`,
    );
    process.exit(0);
  }

  if (args[0] === '--audit') {
    const pluginFlagIdx = args.indexOf('--plugin');
    const pluginId = pluginFlagIdx !== -1 ? args[pluginFlagIdx + 1] : undefined;
    const staleArg = args.find(
      (a, idx) =>
        idx > 0 && a !== '--plugin' && (pluginFlagIdx === -1 || idx !== pluginFlagIdx + 1),
    );
    const result = auditStaleVersions(process.cwd(), staleArg, pluginId);
    if (result.mismatches.length > 0 || result.staleHits.length > 0) {
      for (const m of result.mismatches) {
        console.error(`MISMATCH: ${m}`);
      }
      for (const h of result.staleHits) {
        console.error(`STALE: ${h}`);
      }
      process.exit(1);
    }
    console.log(`Version audit passed: ${result.expected} (no drift or stale references).`);
    process.exit(0);
  }

  if (args[0] === '--plugin') {
    const pluginId = args[1];
    const bumpArg = args[2];
    if (!pluginId || !bumpArg) {
      console.error('Usage: node scripts/bump-version.ts --plugin <id> <patch|minor|major|X.Y.Z>');
      process.exit(1);
    }
    const { previous, next, updatedFiles } = bumpPluginVersions(pluginId, bumpArg, process.cwd());
    console.log(`Bumped plugin "${pluginId}" ${previous} -> ${next}`);
    for (const file of updatedFiles) {
      console.log(`  updated ${file}`);
    }
    console.log(
      `\nNext steps: update plugins/${pluginId}/CHANGELOG.md (and scripts/validate-package.py if version-pinned), commit, and tag ${pluginId}/v${next}.`,
    );
    process.exit(0);
  }

  const { previous, next, updatedFiles } = bumpVersions(args[0], process.cwd());
  console.log(`Bumped Organon marketplace version ${previous} -> ${next}`);
  for (const file of updatedFiles) {
    console.log(`  updated ${file}`);
  }
  console.log(`\nNext steps: update RELEASE-NOTES.md, commit, and tag v${next}.`);
}

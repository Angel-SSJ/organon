import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { deflateRawSync } from 'node:zlib';

const OPENAI_CANONICAL_CATEGORIES = new Set([
  'Productivity',
  'Creativity',
  'Developer Tools',
  'Business & Operations',
  'Data & Analytics',
  'Communication',
  'Education & Research',
  'Security',
  'Finance',
  'Healthcare',
  'Travel',
  'Entertainment',
  'Other',
]);

const SKIPPED_NAMES = new Set(['__pycache__', '.pytest_cache', '.DS_Store', 'Thumbs.db']);

export interface ZipEntry {
  name: string;
  data: Buffer;
}

export interface PackagedCodexPlugin {
  pluginId: string;
  version: string;
  zipPath: string;
  entryCount: number;
  bytes: number;
  entries: string[];
}

// Precompute IEEE 802.3 CRC-32 lookup table (zero external dependencies).
const CRC32_TABLE = new Uint32Array(256);
for (let i = 0; i < 256; i += 1) {
  let c = i;
  for (let bit = 0; bit < 8; bit += 1) {
    c = (c & 1) !== 0 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
  }
  CRC32_TABLE[i] = c >>> 0;
}

function crc32(buf: Buffer): number {
  let c = 0xffffffff;
  for (let i = 0; i < buf.length; i += 1) {
    c = CRC32_TABLE[(c ^ buf[i]) & 0xff] ^ (c >>> 8);
  }
  return (c ^ 0xffffffff) >>> 0;
}

/**
 * Creates a standard ZIP archive buffer with UTF-8 POSIX entry names and Deflate compression.
 */
export function buildZipBuffer(entries: ZipEntry[]): Buffer {
  const localParts: Buffer[] = [];
  const centralParts: Buffer[] = [];
  let offset = 0;

  // Deterministic DOS timestamp (2026-01-01 00:00:00).
  const dosTime = 0;
  const dosDate = ((2026 - 1980) << 9) | (1 << 5) | 1;

  for (const entry of entries) {
    const posixName = entry.name.replaceAll('\\', '/').replace(/^\/+/, '');
    const nameBuf = Buffer.from(posixName, 'utf8');
    const uncompressed = entry.data;
    const compressed = deflateRawSync(uncompressed, { level: 9 });
    const useDeflate = compressed.length < uncompressed.length;
    const payload = useDeflate ? compressed : uncompressed;
    const method = useDeflate ? 8 : 0;
    const checksum = crc32(uncompressed);

    const localHeader = Buffer.alloc(30);
    localHeader.writeUInt32LE(0x04034b50, 0); // Local file header signature
    localHeader.writeUInt16LE(20, 4); // Version needed to extract (2.0)
    localHeader.writeUInt16LE(0x0800, 6); // UTF-8 filename flag
    localHeader.writeUInt16LE(method, 8);
    localHeader.writeUInt16LE(dosTime, 10);
    localHeader.writeUInt16LE(dosDate, 12);
    localHeader.writeUInt32LE(checksum, 14);
    localHeader.writeUInt32LE(payload.length, 18);
    localHeader.writeUInt32LE(uncompressed.length, 22);
    localHeader.writeUInt16LE(nameBuf.length, 26);
    localHeader.writeUInt16LE(0, 28);

    localParts.push(localHeader, nameBuf, payload);

    const centralHeader = Buffer.alloc(46);
    centralHeader.writeUInt32LE(0x02014b50, 0); // Central directory signature
    centralHeader.writeUInt16LE(20, 4); // Version made by
    centralHeader.writeUInt16LE(20, 6); // Version needed
    centralHeader.writeUInt16LE(0x0800, 8); // UTF-8 filename flag
    centralHeader.writeUInt16LE(method, 10);
    centralHeader.writeUInt16LE(dosTime, 12);
    centralHeader.writeUInt16LE(dosDate, 14);
    centralHeader.writeUInt32LE(checksum, 16);
    centralHeader.writeUInt32LE(payload.length, 20);
    centralHeader.writeUInt32LE(uncompressed.length, 24);
    centralHeader.writeUInt16LE(nameBuf.length, 28);
    centralHeader.writeUInt16LE(0, 30);
    centralHeader.writeUInt16LE(0, 32);
    centralHeader.writeUInt16LE(0, 34);
    centralHeader.writeUInt16LE(0, 36);
    centralHeader.writeUInt32LE(0, 38);
    centralHeader.writeUInt32LE(offset, 42);

    centralParts.push(centralHeader, nameBuf);
    offset += localHeader.length + nameBuf.length + payload.length;
  }

  const centralDir = Buffer.concat(centralParts);
  const eocd = Buffer.alloc(22);
  eocd.writeUInt32LE(0x06054b50, 0); // End of central directory signature
  eocd.writeUInt16LE(0, 4);
  eocd.writeUInt16LE(0, 6);
  eocd.writeUInt16LE(entries.length, 8);
  eocd.writeUInt16LE(entries.length, 10);
  eocd.writeUInt32LE(centralDir.length, 12);
  eocd.writeUInt32LE(offset, 16);
  eocd.writeUInt16LE(0, 20);

  return Buffer.concat([...localParts, centralDir, eocd]);
}

function walkRelativeFiles(baseDir: string, relPrefix: string): ZipEntry[] {
  const results: ZipEntry[] = [];
  if (!fs.existsSync(baseDir)) {
    return results;
  }
  const items = fs
    .readdirSync(baseDir, { withFileTypes: true })
    .sort((a, b) => a.name.localeCompare(b.name));
  for (const item of items) {
    if (SKIPPED_NAMES.has(item.name) || item.name.endsWith('.pyc')) {
      continue;
    }
    const full = path.join(baseDir, item.name);
    const zipRel = `${relPrefix}/${item.name}`.replaceAll('\\', '/');
    if (item.isDirectory()) {
      results.push(...walkRelativeFiles(full, zipRel));
    } else if (item.isFile()) {
      results.push({ name: zipRel, data: fs.readFileSync(full) });
    }
  }
  return results;
}

function validateSvgMinimumSquare(svgPath: string, label: string): void {
  const raw = fs.readFileSync(svgPath, 'utf8');
  const vb = raw.match(/viewBox=["']\s*0\s+0\s+(\d+(?:\.\d+)?)\s+(\d+(?:\.\d+)?)\s*["']/i);
  if (!vb) {
    throw new Error(`${label}: missing numeric square viewBox in ${svgPath}`);
  }
  const w = Number(vb[1]);
  const h = Number(vb[2]);
  if (w !== h || w < 48) {
    throw new Error(`${label}: SVG dimensions ${w}x${h} fail OpenAI's minimum 48x48 square rule`);
  }
}

function sanitizeCodexManifestForSkillsOnly(
  rawManifest: Record<string, unknown>,
  pluginDir: string,
): Record<string, unknown> {
  const manifest = structuredClone(rawManifest);
  // OpenAI public directory disallows lifecycle hooks and requires domain ownership
  // verification for remote MCP servers. Strip both for skills-only ZIP submissions.
  delete manifest.hooks;
  delete manifest.mcpServers;

  const iface = manifest.interface as Record<string, unknown> | undefined;
  if (!iface || typeof iface !== 'object') {
    throw new Error(`Missing "interface" object in .codex-plugin/plugin.json`);
  }

  const displayName = String(iface.displayName ?? '');
  if (!displayName || displayName.length > 30) {
    throw new Error(`interface.displayName must be 1..30 chars (got ${displayName.length})`);
  }
  const shortDescription = String(iface.shortDescription ?? '');
  if (!shortDescription || shortDescription.length > 30) {
    throw new Error(
      `interface.shortDescription must be 1..30 chars (got ${shortDescription.length})`,
    );
  }
  const category = String(iface.category ?? '');
  if (!OPENAI_CANONICAL_CATEGORIES.has(category)) {
    throw new Error(
      `interface.category "${category}" is not a canonical OpenAI category (${[...OPENAI_CANONICAL_CATEGORIES].join(', ')})`,
    );
  }
  if (Array.isArray(manifest.keywords) && manifest.keywords.length > 25) {
    throw new Error(`keywords exceeds OpenAI limit of 25 (got ${manifest.keywords.length})`);
  }
  if (Array.isArray(iface.defaultPrompt)) {
    if (iface.defaultPrompt.length > 3) {
      throw new Error(`interface.defaultPrompt exceeds limit of 3`);
    }
    for (const prompt of iface.defaultPrompt) {
      if (typeof prompt !== 'string' || prompt.length > 128) {
        throw new Error(`interface.defaultPrompt entry exceeds 128 chars`);
      }
    }
  }

  for (const field of ['logo', 'composerIcon'] as const) {
    const relPath = iface[field];
    if (typeof relPath !== 'string' || !relPath.startsWith('./')) {
      throw new Error(`interface.${field} must be a "./"-prefixed relative path`);
    }
    const target = path.resolve(pluginDir, relPath);
    if (!fs.existsSync(target)) {
      throw new Error(`interface.${field} target does not exist: ${relPath}`);
    }
    if (target.toLowerCase().endsWith('.svg')) {
      validateSvgMinimumSquare(target, `interface.${field}`);
    }
  }

  return manifest;
}

/**
 * Packages one Organon plugin as a clean skills-only ZIP ready for
 * https://platform.openai.com/plugins upload.
 */
export function packageCodexSkillsZip(
  pluginId: string,
  options: { rootDir?: string; outDir?: string } = {},
): PackagedCodexPlugin {
  const rootDir = options.rootDir ?? process.cwd();
  const outDir = options.outDir ?? path.join(rootDir, 'dist', 'codex');
  const pluginDir = path.join(rootDir, 'plugins', pluginId);
  const codexManifestPath = path.join(pluginDir, '.codex-plugin', 'plugin.json');

  if (!fs.existsSync(codexManifestPath)) {
    throw new Error(`Missing Codex manifest: plugins/${pluginId}/.codex-plugin/plugin.json`);
  }

  const rawManifest = JSON.parse(fs.readFileSync(codexManifestPath, 'utf8')) as Record<
    string,
    unknown
  >;
  const sanitized = sanitizeCodexManifestForSkillsOnly(rawManifest, pluginDir);
  const version = String(sanitized.version ?? '0.1.0');

  const entries: ZipEntry[] = [
    {
      name: '.codex-plugin/plugin.json',
      data: Buffer.from(`${JSON.stringify(sanitized, null, 2)}\n`, 'utf8'),
    },
  ];

  // Include referenced icon assets from interface.
  const iface = sanitized.interface as Record<string, unknown>;
  const assetRelPaths = new Set<string>();
  for (const key of ['logo', 'logoDark', 'composerIcon', 'composerIconDark']) {
    const val = iface[key];
    if (typeof val === 'string' && val.startsWith('./')) {
      assetRelPaths.add(val.slice(2));
    }
  }
  for (const relAsset of [...assetRelPaths].sort()) {
    const full = path.join(pluginDir, relAsset);
    if (fs.existsSync(full)) {
      entries.push({ name: relAsset, data: fs.readFileSync(full) });
    }
  }

  // Include all plugin skills.
  entries.push(...walkRelativeFiles(path.join(pluginDir, 'skills'), 'skills'));

  // Include README.md and LICENSE (falling back to root LICENSE).
  const readmePath = path.join(pluginDir, 'README.md');
  if (fs.existsSync(readmePath)) {
    entries.push({ name: 'README.md', data: fs.readFileSync(readmePath) });
  }
  const licensePath = fs.existsSync(path.join(pluginDir, 'LICENSE'))
    ? path.join(pluginDir, 'LICENSE')
    : path.join(rootDir, 'LICENSE');
  if (fs.existsSync(licensePath)) {
    entries.push({ name: 'LICENSE', data: fs.readFileSync(licensePath) });
  }

  entries.sort((a, b) => a.name.localeCompare(b.name));
  const zipBuffer = buildZipBuffer(entries);

  fs.mkdirSync(outDir, { recursive: true });
  const zipPath = path.join(outDir, `${pluginId}-v${version}.zip`);
  fs.writeFileSync(zipPath, zipBuffer);

  return {
    pluginId,
    version,
    zipPath,
    entryCount: entries.length,
    bytes: zipBuffer.length,
    entries: entries.map((e) => e.name),
  };
}

/**
 * Packages all plugins under `plugins/` (or a single `--plugin <id>`).
 */
export function packageAllCodexZips(
  options: { rootDir?: string; outDir?: string; pluginId?: string } = {},
): PackagedCodexPlugin[] {
  const rootDir = options.rootDir ?? process.cwd();
  if (options.pluginId) {
    return [packageCodexSkillsZip(options.pluginId, options)];
  }
  const pluginsDir = path.join(rootDir, 'plugins');
  const ids = fs
    .readdirSync(pluginsDir, { withFileTypes: true })
    .filter((d) => d.isDirectory() && fs.existsSync(path.join(pluginsDir, d.name, '.codex-plugin')))
    .map((d) => d.name)
    .sort();
  return ids.map((id) => packageCodexSkillsZip(id, options));
}

function isMainModule(): boolean {
  const entry = process.argv[1];
  return Boolean(entry && import.meta.url === pathToFileURL(path.resolve(entry)).href);
}

if (isMainModule()) {
  const args = process.argv.slice(2);
  if (args.includes('--help') || args.includes('-h')) {
    console.log(
      'Usage: pnpm run package:codex [-- --plugin <id>] [-- --out <dir>]\n\nBuilds clean skills-only ZIP archives for https://platform.openai.com/plugins.',
    );
    process.exit(0);
  }
  const pluginFlag = args.indexOf('--plugin');
  const outFlag = args.indexOf('--out');
  const pluginId = pluginFlag !== -1 ? args[pluginFlag + 1] : undefined;
  const outDir = outFlag !== -1 ? path.resolve(args[outFlag + 1]) : undefined;

  const results = packageAllCodexZips({ pluginId, outDir });
  for (const res of results) {
    const relOut = path.relative(process.cwd(), res.zipPath).replaceAll('\\', '/');
    console.log(
      `Packaged ${res.pluginId}@${res.version} -> ${relOut} (${res.entryCount} files, ${(res.bytes / 1024).toFixed(1)} KB)`,
    );
  }
  console.log('\nUpload ZIPs at: https://platform.openai.com/plugins');
}

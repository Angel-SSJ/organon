import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { describe, it } from 'node:test';
import { packageAllCodexZips } from '../scripts/package-codex-zip.ts';

describe('Codex skills-only ZIP packager', () => {
  it('packages kosmos, morpho, and hephaestus as valid skills-only ZIP archives', () => {
    const tempOut = fs.mkdtempSync(path.join(os.tmpdir(), 'organon-codex-zip-'));
    try {
      const results = packageAllCodexZips({ outDir: tempOut });
      assert.deepEqual(
        results.map((r) => r.pluginId),
        ['hephaestus', 'kosmos', 'morpho'],
      );

      for (const res of results) {
        assert.ok(fs.existsSync(res.zipPath));
        const rawZip = fs.readFileSync(res.zipPath);
        // ZIP local file header magic "PK\x03\x04".
        assert.equal(rawZip.readUInt32LE(0), 0x04034b50);
        assert.ok(res.entries.includes('.codex-plugin/plugin.json'));
        assert.ok(res.entries.includes('assets/logo.svg'));
        assert.ok(res.entries.includes('assets/composer-icon.svg'));
        assert.ok(res.entries.includes('README.md'));
        assert.ok(res.entries.includes('LICENSE'));
        assert.ok(res.entries.some((e) => e.startsWith('skills/') && e.endsWith('/SKILL.md')));

        // Must exclude non-Codex manifests and MCP/hook configs.
        assert.equal(res.entries.includes('plugin.json'), false);
        assert.equal(res.entries.includes('mcp.json'), false);
        assert.equal(res.entries.includes('.mcp.json'), false);
        assert.equal(res.entries.includes('mcp_config.json'), false);
        assert.equal(
          res.entries.some((e) => e.startsWith('.claude-plugin/')),
          false,
        );
      }
    } finally {
      fs.rmSync(tempOut, { recursive: true, force: true });
    }
  });
});

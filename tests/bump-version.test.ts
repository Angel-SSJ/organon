import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { describe, it } from 'node:test';
import {
  auditStaleVersions,
  bumpPluginVersions,
  bumpVersions,
  checkVersions,
  computeNextVersion,
} from '../scripts/bump-version.ts';

describe('bump-version', () => {
  it('computes patch, minor, major, and explicit semver values', () => {
    assert.equal(computeNextVersion('0.1.0', 'patch'), '0.1.1');
    assert.equal(computeNextVersion('0.1.0', 'minor'), '0.2.0');
    assert.equal(computeNextVersion('0.1.0', 'major'), '1.0.0');
    assert.equal(computeNextVersion('0.1.0', '2.3.4'), '2.3.4');
  });

  it('syncs marketplace targets independently and validates/bumps per-plugin manifests', () => {
    const tempDir = fs.mkdtempSync(path.join(os.tmpdir(), 'organon-bump-'));
    try {
      fs.mkdirSync(path.join(tempDir, '.claude-plugin'), { recursive: true });
      fs.mkdirSync(path.join(tempDir, 'plugins', 'demo', '.claude-plugin'), { recursive: true });
      fs.writeFileSync(
        path.join(tempDir, 'package.json'),
        `${JSON.stringify({ name: 'organon', version: '0.1.0' }, null, 2)}\n`,
        'utf8',
      );
      fs.writeFileSync(
        path.join(tempDir, '.claude-plugin', 'marketplace.json'),
        `${JSON.stringify(
          {
            name: 'organon',
            metadata: { version: '0.1.0' },
            plugins: [{ name: 'demo', version: '0.1.0' }],
          },
          null,
          2,
        )}\n`,
        'utf8',
      );
      fs.writeFileSync(
        path.join(tempDir, 'plugins', 'demo', 'plugin.json'),
        `${JSON.stringify({ name: 'demo', version: '0.1.0' }, null, 2)}\n`,
        'utf8',
      );
      fs.writeFileSync(
        path.join(tempDir, 'plugins', 'demo', '.claude-plugin', 'plugin.json'),
        `${JSON.stringify({ name: 'demo', version: '0.1.0' }, null, 2)}\n`,
        'utf8',
      );
      fs.writeFileSync(
        path.join(tempDir, '.version-bump.json'),
        JSON.stringify(
          {
            sourceOfTruth: { file: 'package.json', path: 'version' },
            targets: [
              { file: 'package.json', format: 'json', path: 'version' },
              { file: '.claude-plugin/marketplace.json', format: 'json', path: 'metadata.version' },
            ],
            syncPluginManifests: false,
            pluginVersionSync: true,
            audit: { exclude: ['.version-bump.json'] },
          },
          null,
          2,
        ),
        'utf8',
      );

      assert.deepEqual(checkVersions(tempDir).mismatches, []);

      // Bump plugin independently without changing marketplace version.
      const pluginBump = bumpPluginVersions('demo', 'minor', tempDir);
      assert.equal(pluginBump.previous, '0.1.0');
      assert.equal(pluginBump.next, '0.2.0');
      const afterPluginBump = checkVersions(tempDir);
      assert.equal(afterPluginBump.expected, '0.1.0');
      assert.equal(afterPluginBump.plugins.demo, '0.2.0');
      assert.deepEqual(afterPluginBump.mismatches, []);

      // Bump marketplace independently without altering plugin version.
      const marketBump = bumpVersions('patch', tempDir);
      assert.equal(marketBump.previous, '0.1.0');
      assert.equal(marketBump.next, '0.1.1');
      const afterMarketBump = checkVersions(tempDir);
      assert.equal(afterMarketBump.expected, '0.1.1');
      assert.equal(afterMarketBump.plugins.demo, '0.2.0');
      assert.deepEqual(afterMarketBump.mismatches, []);

      // Introduce stale doc reference in plugin and confirm scoped --audit catches it.
      fs.writeFileSync(
        path.join(tempDir, 'plugins', 'demo', 'stale.md'),
        'Still referencing 0.1.0\n',
        'utf8',
      );
      const audit = auditStaleVersions(tempDir, '0.1.0', 'demo');
      assert.equal(audit.staleHits.length, 1);
      assert.ok(audit.staleHits[0].includes('plugins/demo/stale.md'));

      // Introduce internal plugin manifest drift and confirm --check catches it.
      fs.writeFileSync(
        path.join(tempDir, 'plugins', 'demo', '.claude-plugin', 'plugin.json'),
        `${JSON.stringify({ name: 'demo', version: '0.1.0' }, null, 2)}\n`,
        'utf8',
      );
      assert.equal(checkVersions(tempDir).mismatches.length, 1);
    } finally {
      fs.rmSync(tempDir, { recursive: true, force: true });
    }
  });
});

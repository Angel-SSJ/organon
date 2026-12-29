import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { describe, it } from 'node:test';

describe('OpenCode dual V1 + V2 plugin', () => {
  it('exposes only V1 OrganonPlugin function and V2 default object from marketplace.js', async () => {
    const mod = (await import('../.opencode/plugins/marketplace.js')) as Record<string, unknown>;

    // Critical V1 safety check: OpenCode V1 calls EVERY exported function with the V1 input object.
    const exportedFunctions = Object.entries(mod)
      .filter(([, value]) => typeof value === 'function')
      .map(([key]) => key);
    assert.deepEqual(exportedFunctions, ['OrganonPlugin']);

    // V2 check: default export must be a plain object with `id` and `setup` function.
    const v2 = mod.default as { id?: string; setup?: unknown };
    assert.equal(typeof v2, 'object');
    assert.equal(v2.id, 'organon');
    assert.equal(typeof v2.setup, 'function');
  });

  it('registers all plugin skill directories via the OpenCode V1 config hook', async () => {
    const { OrganonPlugin } = await import('../.opencode/plugins/marketplace.js');
    const plugin = await OrganonPlugin();
    assert.equal(typeof plugin.config, 'function');

    const config: { skills?: { paths?: string[] } } = {};
    await plugin.config(config);

    const paths = config.skills?.paths ?? [];
    assert.equal(paths.length, 3);
    assert.ok(paths.some((p) => p.endsWith(path.join('plugins', 'kosmos', 'skills'))));
    assert.ok(paths.some((p) => p.endsWith(path.join('plugins', 'morpho', 'skills'))));
    assert.ok(paths.some((p) => p.endsWith(path.join('plugins', 'hephaestus', 'skills'))));

    // Re-running config hook must not duplicate paths.
    await plugin.config(config);
    assert.equal(config.skills?.paths?.length, 3);
  });

  it('registers all 36 skills via OpenCode V2 ctx.skill.transform and isolates single-skill errors', async () => {
    const rootMod = await import('../index.js');
    assert.equal(rootMod.default.id, 'organon');

    const registered: Array<Record<string, string>> = [];
    let shouldThrowFirst = true;

    await rootMod.default.setup({
      skill: {
        transform: async (
          fn: (draft: { add: (skill: Record<string, string>) => void }) => void,
        ) => {
          fn({
            add: (skill) => {
              if (shouldThrowFirst) {
                shouldThrowFirst = false;
                throw new Error('simulated duplicate skill conflict');
              }
              registered.push(skill);
            },
          });
        },
      },
    });

    // 36 total skills (10 kosmos + 10 morpho + 16 hephaestus); 1 threw, 35 succeeded cleanly.
    assert.equal(registered.length, 35);
    for (const skill of registered) {
      assert.ok(skill.id.length > 0);
      assert.equal(skill.id, skill.name);
      assert.ok(skill.description.length > 0);
      assert.ok(path.isAbsolute(skill.path));
      assert.ok(fs.existsSync(skill.path));
      assert.equal('location' in skill, false);
      assert.equal('slash' in skill, false);
      assert.equal(skill.content.startsWith('---'), false);
    }
  });
});

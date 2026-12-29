import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const currentDir = path.dirname(fileURLToPath(import.meta.url));
const repoRoot = path.resolve(currentDir, '..', '..');

/**
 * Discovers all plugin skill directories registered under `plugins/<id>/skills`.
 * Kept internal (unexported) so OpenCode V1 does not invoke it as a plugin factory.
 * @param {string} [rootDir]
 * @returns {string[]}
 */
function discoverPluginSkillDirs(rootDir = repoRoot) {
  const pluginsDir = path.join(rootDir, 'plugins');
  if (!fs.existsSync(pluginsDir)) {
    return [];
  }

  /** @type {string[]} */
  const skillDirs = [];
  for (const entry of fs.readdirSync(pluginsDir, { withFileTypes: true })) {
    if (!entry.isDirectory()) {
      continue;
    }
    const candidate = path.join(pluginsDir, entry.name, 'skills');
    if (fs.existsSync(candidate) && fs.statSync(candidate).isDirectory()) {
      skillDirs.push(candidate);
    }
  }
  return skillDirs.sort();
}

/**
 * Parses YAML frontmatter (`name`, `description`) and strips frontmatter from a SKILL.md file.
 * Zero runtime dependencies so git+https installs work without `node_modules`.
 * @param {string} raw
 * @returns {{ name: string; description: string; content: string } | null}
 */
function parseSkillMarkdown(raw) {
  const normalized = raw.replace(/\r\n/g, '\n');
  const match = normalized.match(/^---\n([\s\S]*?)\n---\n?([\s\S]*)$/);
  if (!match) {
    return null;
  }

  const frontmatter = match[1];
  const content = match[2].trimStart();
  let name = '';
  let description = '';

  for (const line of frontmatter.split('\n')) {
    const kv = line.match(/^([A-Za-z0-9_-]+):\s*(.*)$/);
    if (!kv) {
      continue;
    }
    const key = kv[1];
    let val = kv[2].trim();
    if ((val.startsWith('"') && val.endsWith('"')) || (val.startsWith("'") && val.endsWith("'"))) {
      val = val.slice(1, -1);
    }
    if (key === 'name') {
      name = val;
    } else if (key === 'description') {
      description = val;
    }
  }

  if (!name) {
    return null;
  }
  return { name, description, content };
}

/**
 * Collects all `SKILL.md` entries across every `plugins/<id>/skills/<skill>/SKILL.md`.
 * @param {string} [rootDir]
 * @returns {Array<{ id: string; name: string; description: string; path: string; content: string }>}
 */
function collectSkills(rootDir = repoRoot) {
  /** @type {Array<{ id: string; name: string; description: string; path: string; content: string }>} */
  const skills = [];
  for (const skillsDir of discoverPluginSkillDirs(rootDir)) {
    for (const entry of fs.readdirSync(skillsDir, { withFileTypes: true })) {
      if (!entry.isDirectory()) {
        continue;
      }
      const skillFile = path.join(skillsDir, entry.name, 'SKILL.md');
      if (!fs.existsSync(skillFile)) {
        continue;
      }
      try {
        const parsed = parseSkillMarkdown(fs.readFileSync(skillFile, 'utf8'));
        if (!parsed) {
          continue;
        }
        skills.push({
          id: parsed.name,
          name: parsed.name,
          description: parsed.description,
          path: path.resolve(skillFile),
          content: parsed.content,
        });
      } catch {
        // Ignore unreadable skill files so one bad entry never disables the suite.
      }
    }
  }
  return skills.sort((a, b) => a.name.localeCompare(b.name));
}

/**
 * OpenCode V1 plugin entrypoint (named function export).
 * Registers all `plugins/<id>/skills` directories via the V1 `config` hook.
 */
export async function OrganonPlugin() {
  return {
    /**
     * @param {{ skills?: { paths?: string[] } }} config
     */
    config: async (config) => {
      config.skills ??= {};
      config.skills.paths ??= [];
      for (const dir of discoverPluginSkillDirs()) {
        if (!config.skills.paths.includes(dir)) {
          config.skills.paths.push(dir);
        }
      }
    },
  };
}

/**
 * OpenCode V2 (2.0.4+) plugin definition (`export default { id, setup }`).
 * Registers all Organon skills programmatically via `ctx.skill.transform`.
 */
export default {
  id: 'organon',
  /**
   * @param {{ skill?: { transform?: (fn: (draft: { add: (skill: Record<string, string>) => void }) => void) => Promise<void> | void } }} ctx
   */
  async setup(ctx) {
    if (!ctx?.skill || typeof ctx.skill.transform !== 'function') {
      return;
    }
    const skills = collectSkills();
    await ctx.skill.transform((draft) => {
      if (!draft || typeof draft.add !== 'function') {
        return;
      }
      for (const skill of skills) {
        try {
          draft.add({
            id: skill.id,
            name: skill.name,
            description: skill.description,
            path: skill.path,
            content: skill.content,
          });
        } catch {
          // Guard per-skill registration so a single conflict does not disable the plugin.
        }
      }
    });
  },
};

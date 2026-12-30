import assert from "node:assert/strict";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import test from "node:test";

const script = fileURLToPath(new URL("../../scripts/check-docs-sync.mjs", import.meta.url));

function writeProject(root, sidebarRoute) {
  const files = {
    "README.md": "npx skills add robert-hoffmann/uncle-bob\n",
    "package.json": '{"scripts": {}}',
    "docs/index.md": "# Skills\n",
    "docs/AGENTS.md": "# Documentation guidance\n",
    "docs/install.md": "npx skills add robert-hoffmann/uncle-bob\n",
    "docs/guide/skill-system.md": "# Skill system\n",
    "docs/guide/core-stack.md": "# Core stack\n",
    "docs/guide/routing-model.md": "# Routing\n",
    "docs/guide/references-progressive-disclosure.md": "# Progressive disclosure\n",
    "docs/guide/portability-model.md": "# Portability\n",
    "docs/skills/index.md": "[Example](./ub-example)\n",
    "docs/skills/ub-example.md": "# Example\nSource: `.agents/skills/ub-example/SKILL.md`\n",
    ".agents/skills/ub-example/SKILL.md": "---\nname: ub-example\ndescription: Example skill\n---\n",
    "docs/.vitepress/config.ts": `const base = '/uncle-bob/';
export default {
  base,
  outDir: '../dist',
  srcExclude: ['AGENTS.md'],
  themeConfig: {
    nav: [
      { link : '${sidebarRoute}' },
      { link: '/guide/references-progressive-disclosure' },
      { link: 'https://github.com/robert-hoffmann/uncle-bob' }
    ]
  }
};
`,
  };
  for (const [name, content] of Object.entries(files)) {
    const target = path.join(root, name);
    fs.mkdirSync(path.dirname(target), { recursive: true });
    fs.writeFileSync(target, content);
  }
}

test("concise skill docs and formatted config pass without prescribed sections", (t) => {
  const root = fs.mkdtempSync(path.join(os.tmpdir(), "ub-docs-sync-"));
  t.after(() => fs.rmSync(root, { recursive: true, force: true }));
  writeProject(root, "/skills/ub-example#usage");

  const result = spawnSync(process.execPath, [script], { cwd: root, encoding: "utf8" });

  assert.equal(result.status, 0, result.stdout + result.stderr);
});

test("a missing sidebar route fails even with whitespace before the colon", (t) => {
  const root = fs.mkdtempSync(path.join(os.tmpdir(), "ub-docs-sync-"));
  t.after(() => fs.rmSync(root, { recursive: true, force: true }));
  writeProject(root, "/skills/retired");

  const result = spawnSync(process.execPath, [script], { cwd: root, encoding: "utf8" });

  assert.equal(result.status, 1);
  assert.match(result.stderr, /sidebar\/nav link `\/skills\/retired` has no matching doc page/);
});

test("the collection README validates links relative to the skills directory", (t) => {
  const root = fs.mkdtempSync(path.join(os.tmpdir(), "ub-docs-sync-"));
  t.after(() => fs.rmSync(root, { recursive: true, force: true }));
  writeProject(root, "/skills/ub-example");
  fs.writeFileSync(path.join(root, ".agents/skills/README.md"), "[Setup](ub-example/setup.md)\n");

  const missing = spawnSync(process.execPath, [script], { cwd: root, encoding: "utf8" });
  assert.equal(missing.status, 1);
  assert.match(missing.stderr, /ub-example\/setup\.md/);

  fs.writeFileSync(path.join(root, ".agents/skills/ub-example/setup.md"), "# Setup\n");
  const valid = spawnSync(process.execPath, [script], { cwd: root, encoding: "utf8" });
  assert.equal(valid.status, 0, valid.stdout + valid.stderr);
});

test("literal Pages base is valid and a wrong base is rejected", (t) => {
  const root = fs.mkdtempSync(path.join(os.tmpdir(), "ub-docs-sync-"));
  t.after(() => fs.rmSync(root, { recursive: true, force: true }));
  writeProject(root, "/skills/ub-example");
  const config = path.join(root, "docs/.vitepress/config.ts");
  const literal = fs.readFileSync(config, "utf8")
    .replace("const base = '/uncle-bob/';\n", "")
    .replace("  base,", "  base: '/uncle-bob/',");
  fs.writeFileSync(config, literal);
  const valid = spawnSync(process.execPath, [script], { cwd: root, encoding: "utf8" });
  assert.equal(valid.status, 0, valid.stdout + valid.stderr);
  fs.writeFileSync(config, literal.replace("base: '/uncle-bob/'", "base: '/wrong/'"));
  const invalid = spawnSync(process.execPath, [script], { cwd: root, encoding: "utf8" });
  assert.equal(invalid.status, 1);
  assert.match(invalid.stderr, /Pages base/);
});
